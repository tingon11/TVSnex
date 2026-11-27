package com.tvsnex.agent

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.net.ConnectivityManager
import android.net.LinkProperties
import android.net.Network
import android.net.NetworkCapabilities
import android.net.NetworkRequest
import android.net.VpnService
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.os.ParcelFileDescriptor
import android.provider.Settings
import android.system.ErrnoException
import android.system.Os
import android.system.OsConstants
import android.system.StructPollfd
import android.util.Log
import com.tvsnex.agent.inspect.Dns
import com.tvsnex.agent.net.Flow
import com.tvsnex.agent.net.FlowListener
import com.tvsnex.agent.net.Forwarder
import com.tvsnex.agent.net.Proto
import org.json.JSONArray
import org.json.JSONObject
import java.io.FileOutputStream
import java.net.Inet4Address
import java.net.Inet6Address
import java.net.InetAddress
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.concurrent.ConcurrentHashMap
import java.util.concurrent.atomic.AtomicLong

/**
 * Servizio VPN locale in foreground (impianto ripreso da DroidSnex).
 *
 * La VPN non ha un server remoto: l'interfaccia TUN creata con VpnService.Builder
 * riceve tutti i pacchetti IP delle app (route 0.0.0.0/0 e ::/0). Li leggiamo,
 * registriamo i metadati di destinazione e li inoltriamo con socket normali
 * (vedi [Forwarder]). Nessun root: il consenso VPN lo dà l'utente una volta,
 * oppure il PC lo pre-autorizza con "appops set ... ACTIVATE_VPN allow".
 *
 * Gli eventi vanno a tre destinazioni:
 *  - [EventServer] su 127.0.0.1:8888, letto dal PC tramite `adb forward`;
 *  - [ConnectionLog], file CSV/JSONL scaricabili con `adb pull`;
 *  - [OverlayController], il riquadro in alto a sinistra.
 *
 * Arresto automatico (l'app resta installata):
 *  - il PC sparisce: il programma PC (`tvsnex.py watch`) chiede un watchdog; se per N
 *    secondi non c'è più nessun PC collegato, il servizio si ferma;
 *  - il debug adb viene disattivato nelle impostazioni;
 *  - un thread interno muore (errore) o il processo va in crash (vedi [TvSnexApp]);
 *  - la VPN viene revocata (onRevoke).
 * In ogni caso si chiude la VPN, si toglie l'overlay e si toglie la notifica fissa.
 */
class CaptureService : VpnService(), FlowListener {

    private var tun: ParcelFileDescriptor? = null
    private var forwarder: Forwarder? = null
    private val liveFlows = ConcurrentHashMap<Long, Flow>()
    /** Flussi non ancora scritti nel CSV (in attesa del nome host). */
    private val pendingCsv = ConcurrentHashMap<Long, Flow>()
    private var server: EventServer? = null
    private var log: ConnectionLog? = null
    private var overlay: OverlayController? = null
    private lateinit var apps: AppResolver
    private var netCallback: ConnectivityManager.NetworkCallback? = null
    @Volatile private var upstreamDns: InetAddress = InetAddress.getByName(FALLBACK_DNS)
    private val main = Handler(Looper.getMainLooper())
    private val clock = SimpleDateFormat("HH:mm:ss", Locale.US)

    /** Ultime connessioni per l'overlay: (id flusso, testo). */
    private val recent = ArrayDeque<Pair<Long, String>>()

    // Cache IP -> nome di dominio, alimentata dalle risposte DNS (solo thread del Forwarder)
    private val dnsCache = object : LinkedHashMap<String, String>(1024, 0.75f, true) {
        override fun removeEldestEntry(eldest: MutableMap.MutableEntry<String, String>?) = size > 20000
    }

    private val cm: ConnectivityManager get() = getSystemService(Context.CONNECTIVITY_SERVICE) as ConnectivityManager

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        Strings.load(this)
        when {
            // intent null = Android sta ricreando il servizio dopo che il processo è morto:
            // per requisito dopo un crash il monitoraggio resta fermo.
            intent == null -> { stopCapture(null); return START_NOT_STICKY }
            intent.action == ACTION_STOP -> { stopCapture(null); return START_NOT_STICKY }
            !isRunning -> startCapture()
        }
        return START_NOT_STICKY
    }

    override fun onRevoke() {
        // Un'altra VPN ha preso il posto o l'utente ha revocato il permesso
        stopCapture(Strings.t("err_revoked"))
        super.onRevoke()
    }

    override fun onDestroy() {
        stopCapture(null)
        super.onDestroy()
    }

    private fun startCapture() {
        goForeground()
        apps = AppResolver(this)

        // Prima di attivare la VPN leggiamo i DNS e l'IPv6 della rete reale
        val lp = underlyingLinkProperties()
        lp?.let { updateUpstreamDns(it) }
        val hasIpv6 = lp?.linkAddresses?.any {
            val a = it.address
            a is Inet6Address && !a.isLinkLocalAddress && !a.isSiteLocalAddress && !a.isLoopbackAddress
        } ?: false

        // --- Configurazione dell'interfaccia TUN ---------------------------------
        val builder = Builder()
            .setSession("TVSnex")
            .setMtu(Forwarder.MTU)
            .addAddress(VPN_ADDR4, 30)
            .addRoute("0.0.0.0", 0)        // tutto il traffico IPv4 passa da noi
            .addDnsServer(VIRTUAL_DNS4)    // DNS "finto": lo intercettiamo e rigiriamo al DNS reale
            .setBlocking(false)            // fd non bloccante: il lettore usa poll()
        if (hasIpv6) builder.addAddress(VPN_ADDR6, 128).addRoute("::", 0)
        // La nostra app resta fuori dalla VPN (server 8888 e socket di inoltro); in più protect().
        try { builder.addDisallowedApplication(packageName) } catch (_: Exception) {}
        if (Build.VERSION.SDK_INT >= 29) builder.setMetered(false)
        // Pagina di configurazione della VPN nelle impostazioni = la nostra schermata
        try {
            builder.setConfigureIntent(PendingIntent.getActivity(this, 0, Intent(this, MainActivity::class.java), piFlags()))
        } catch (_: Exception) {}

        val pfd = try { builder.establish() } catch (e: Exception) { Log.e(TAG, "establish", e); null }
        if (pfd == null) {
            // establish() ritorna null se il permesso VPN non è stato concesso
            stopCapture(Strings.t("err_no_permission"))
            return
        }
        tun = pfd
        lastError = null
        Prefs.get(this).edit().remove(Prefs.LAST_STOP_REASON).apply()

        log = ConnectionLog(this).also { it.open(); logFile = it.csvName }
        server = EventServer(PORT).also { it.start(); currentServer = it }
        val tunOut = FileOutputStream(pfd.fileDescriptor)
        val fwd = Forwarder({ protect(it) }, { protect(it) }, { tunOut.write(it) }, this,
            InetAddress.getByName(VIRTUAL_DNS4).address) { upstreamDns }
        forwarder = fwd
        isRunning = true
        startedAt = System.currentTimeMillis()
        totalConnections.set(0)

        guarded("Forwarder") { fwd.run() }

        // Thread lettore: ogni read() sul TUN restituisce esattamente un pacchetto IP.
        // poll() con timeout invece di una read() bloccante: così il thread si accorge
        // dello stop anche se non arrivano pacchetti.
        guarded("TunReader") {
            val fd = pfd.fileDescriptor
            val buf = ByteArray(Forwarder.MTU + 100)
            val pollFd = StructPollfd().apply { this.fd = fd; events = OsConstants.POLLIN.toShort() }
            while (isRunning) {
                if (Os.poll(arrayOf(pollFd), 500) <= 0) continue
                val n = try { Os.read(fd, buf, 0, buf.size) } catch (e: ErrnoException) {
                    if (e.errno == OsConstants.EAGAIN || e.errno == OsConstants.EINTR) continue
                    if (!isRunning) break else throw e
                }
                if (n > 0) fwd.submit(buf.copyOf(n))
            }
        }

        registerNetworkWatcher()

        emit(JSONObject().put("ev", "status").put("vpn", true).put("ipv6", hasIpv6)
            .put("dns_upstream", upstreamDns.hostAddress).put("sdk", Build.VERSION.SDK_INT)
            .put("device", "${Build.MANUFACTURER} ${Build.MODEL}").put("ts", System.currentTimeMillis() / 1000))
        Log.i(TAG, "capture started (ipv6=$hasIpv6, dns=${upstreamDns.hostAddress}, sdk=${Build.VERSION.SDK_INT})")

        // Overlay (se il permesso c'è) e aggiornamento ogni secondo
        overlay = OverlayController(this).also { if (!it.show()) Log.w(TAG, "overlay non disponibile (permesso?)") }
        main.post(ticker)

        // Watchdog: PC sparito oltre il tempo di grazia, oppure debug adb disattivato
        guarded("Watchdog", fatalOnExit = false) {
            while (isRunning) {
                try { Thread.sleep(2000) } catch (_: InterruptedException) { break }
                if (!isRunning) break
                if (server?.watchdogExpired == true) { main.post { stopCapture(Strings.t("err_pc_lost")) }; break }
                if (adbDisabled()) { main.post { stopCapture(Strings.t("err_adb_off")) }; break }
            }
        }

        // Traffico live: ogni secondo i contatori di byte delle connessioni aperte che
        // sono cambiati (solo per il PC, non finiscono nello storico né nel file).
        guarded("TrafficStats", fatalOnExit = false) {
            val reported = HashMap<Long, Long>()
            while (isRunning) {
                try { Thread.sleep(1000) } catch (_: InterruptedException) { break }
                val arr = JSONArray()
                for (f in liveFlows.values) {
                    val out = f.bytesOut; val inb = f.bytesIn
                    if (reported.put(f.id, out + inb) != out + inb) arr.put(JSONArray().put(f.id).put(out).put(inb))
                }
                reported.keys.retainAll(liveFlows.keys)
                if (arr.length() > 0) server?.emit(JSONObject().put("ev", "bytes")
                    .put("ts", System.currentTimeMillis() / 1000).put("flows", arr), keepInHistory = false)
                // flussi rimasti senza nome host per più di 3 s: nel CSV con il solo IP
                val now = System.currentTimeMillis()
                for (f in pendingCsv.values) if (now - f.startMs > 3000) writeCsv(f)
            }
        }
    }

    /**
     * Avvia un thread di lavoro. Se muore per un errore (o, per i thread essenziali,
     * termina mentre la cattura è attiva) il monitoraggio si ferma: meglio fermarsi
     * che lasciare una VPN che non inoltra più il traffico.
     */
    private fun guarded(name: String, fatalOnExit: Boolean = true, body: () -> Unit) {
        Thread({
            var reason: String? = null
            try { body() } catch (t: Throwable) {
                Log.e(TAG, "$name: errore", t)
                reason = "$name: ${t.javaClass.simpleName} ${t.message ?: ""}".trim()
            }
            if (isRunning && (reason != null || fatalOnExit)) {
                val r = Strings.t("err_internal", reason ?: "$name terminato")
                main.post { stopCapture(r) }
            }
        }, name).apply { isDaemon = true; start() }
    }

    private val ticker = object : Runnable {
        override fun run() {
            if (!isRunning) return
            val ov = overlay
            if (ov != null && !ov.isShown) ov.show()   // permesso overlay concesso dopo l'avvio
            main.postDelayed(this, 1000)
        }
    }

    private fun adbDisabled(): Boolean = try {
        Settings.Global.getInt(contentResolver, Settings.Global.ADB_ENABLED, 1) == 0
    } catch (_: Exception) { false }

    // --------------------------------------------------------------- rete reale

    /** LinkProperties della rete reale (non la nostra VPN), compatibile con Android 5. */
    @Suppress("DEPRECATION")
    private fun underlyingLinkProperties(): LinkProperties? = try {
        val net: Network? = if (Build.VERSION.SDK_INT >= 23) cm.activeNetwork
        else cm.allNetworks.firstOrNull { n ->
            val caps = cm.getNetworkCapabilities(n)
            caps != null && caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET) &&
                !caps.hasTransport(NetworkCapabilities.TRANSPORT_VPN) && cm.getNetworkInfo(n)?.isConnected == true
        }
        net?.let { cm.getLinkProperties(it) }
    } catch (_: Exception) { null }

    /** Se cambia rete (Wi-Fi <-> Ethernet) aggiorniamo il DNS di upstream. */
    private fun registerNetworkWatcher() {
        val cb = object : ConnectivityManager.NetworkCallback() {
            override fun onLinkPropertiesChanged(network: Network, linkProperties: LinkProperties) {
                if (linkProperties.interfaceName?.startsWith("tun") == true) return
                updateUpstreamDns(linkProperties)
            }
        }
        try {
            if (Build.VERSION.SDK_INT >= 24) cm.registerDefaultNetworkCallback(cb)
            else cm.registerNetworkCallback(NetworkRequest.Builder()
                .addCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET)
                .removeCapability(NetworkCapabilities.NET_CAPABILITY_NOT_VPN).build(), cb)
            netCallback = cb
        } catch (_: Exception) {}
    }

    private fun updateUpstreamDns(lp: LinkProperties) {
        val servers = lp.dnsServers.filter { it.hostAddress != VIRTUAL_DNS4 }
        val pick = servers.firstOrNull { it is Inet4Address } ?: servers.firstOrNull()
        if (pick != null) upstreamDns = pick
    }

    // --------------------------------------------------------------- arresto

    /** Ferma tutto: VPN, overlay, server, registro, notifica. [reason] null = stop richiesto. */
    private fun stopCapture(reason: String?) {
        main.removeCallbacks(ticker)
        overlay?.hide(); overlay = null
        if (!isRunning && tun == null) {
            if (reason != null) rememberStop(reason)
            stopForegroundCompat(); stopSelf(); return
        }
        isRunning = false
        if (reason != null) rememberStop(reason)
        Log.i(TAG, "capture stopped: ${reason ?: "richiesta"}")
        emit(JSONObject().put("ev", "status").put("vpn", false).put("ts", System.currentTimeMillis() / 1000)
            .apply { if (reason != null) put("reason", reason) })
        for (f in pendingCsv.values) writeCsv(f)
        forwarder?.stop(); forwarder = null
        try { tun?.close() } catch (_: Exception) {}   // chiude la VPN e sblocca il lettore
        tun = null
        netCallback?.let { try { cm.unregisterNetworkCallback(it) } catch (_: Exception) {} }
        netCallback = null
        val srv = server; server = null; currentServer = null
        val lg = log; log = null
        // piccolo ritardo per lasciar arrivare l'evento "vpn:false" al PC
        Thread({ try { Thread.sleep(300) } catch (_: Exception) {}; srv?.stop(); lg?.close() }, "stop").start()
        activeConnections = 0
        liveFlows.clear(); pendingCsv.clear()
        synchronized(recent) { recent.clear() }
        stopForegroundCompat()
        if (reason != null) notifyStopped(reason)
        stopSelf()
        closeApp()
    }

    /**
     * Monitoraggio finito (Stop dal PC o dalla TV, PC perso, adb spento, VPN revocata): l'app si chiude.
     * Si chiude la schermata e, poco dopo (il tempo di mandare "vpn:false" al PC e chiudere i file),
     * termina il processo. L'app resta installata; la notifica "fermato" con il motivo resta.
     */
    private fun closeApp() {
        MainActivity.closeIfOpen()
        main.postDelayed({
            if (!isRunning) android.os.Process.killProcess(android.os.Process.myPid())
        }, 1500)
    }

    private fun rememberStop(reason: String) {
        lastError = reason
        Prefs.get(this).edit().putString(Prefs.LAST_STOP_REASON, reason).apply()
    }

    // ------------------------------------------------------------- FlowListener

    override fun onNewFlow(f: Flow) {
        val src = InetAddress.getByAddress(f.src)
        val dst = InetAddress.getByAddress(f.dst)
        f.uid = apps.uidFor(f.proto, src, f.srcPort, dst, f.dstPort)
        f.app = apps.nameFor(f.uid)
        if (f.host == null) {
            dnsCache[dst.hostAddress ?: ""]?.let { f.host = it; f.hostSource = "dns" }
        }
        totalConnections.incrementAndGet()
        liveFlows[f.id] = f
        activeConnections = (forwarder?.activeCount ?: 0) + 1
        emit(flowJson("conn", f))
        if (!isDnsFlow(f)) {
            pendingCsv[f.id] = f
            if (f.host != null) writeCsv(f)
            addRecent(f)
        }
    }

    override fun onHostFound(f: Flow) {
        emit(JSONObject().put("ev", "update").put("id", f.id)
            .put("ts", System.currentTimeMillis() / 1000).put("host", f.host).put("host_src", f.hostSource))
        if (pendingCsv.containsKey(f.id)) writeCsv(f)
        addRecent(f)
    }

    override fun onClosed(f: Flow) {
        liveFlows.remove(f.id)
        if (pendingCsv.containsKey(f.id)) writeCsv(f)
        activeConnections = forwarder?.activeCount ?: 0
        val now = System.currentTimeMillis()
        val o = JSONObject().put("ev", "close").put("id", f.id).put("ts", now / 1000)
            .put("bytes_out", f.bytesOut).put("bytes_in", f.bytesIn).put("duration_ms", now - f.startMs)
        f.error?.let { o.put("error", it) }
        emit(o)
    }

    override fun onDnsAnswers(answers: List<Pair<String, String>>) {
        for ((ip, name) in answers) dnsCache[ip] = name
    }

    override fun onDnsResponse(f: Flow, r: Dns.Response, rttMs: Long) {
        var srv = InetAddress.getByAddress(f.dst).hostAddress
        if (srv == VIRTUAL_DNS4) srv = upstreamDns.hostAddress
        emit(JSONObject().put("ev", "dns").put("ts", System.currentTimeMillis() / 1000)
            .put("app", f.app).put("app_label", apps.labelFor(f.app)).put("uid", f.uid).put("qname", r.qname).put("qtype", Dns.typeName(r.qtype))
            .put("rcode", r.rcode).put("answers", JSONArray(r.answers)).put("cnames", JSONArray(r.cnames))
            .put("server", srv).put("rtt_ms", rttMs).put("ttl", r.ttl).put("conn", f.id))
        // Anche le query DNS finiscono nel CSV: mostrano i domini cercati anche quando
        // la connessione vera (es. QUIC) non rivela il nome.
        if (r.qname.isNotEmpty()) log?.connection(System.currentTimeMillis(), f.app, apps.labelFor(f.app), "DNS",
            r.qname, r.answers.firstOrNull() ?: srv ?: "", 53, Dns.typeName(r.qtype))
    }

    private fun isDnsFlow(f: Flow) = f.dstPort == 53

    private fun writeCsv(f: Flow) {
        if (pendingCsv.remove(f.id) == null) return
        log?.connection(f.startMs, f.app, apps.labelFor(f.app), if (f.proto == Proto.TCP) "TCP" else "UDP",
            f.host, dstIp(f), f.dstPort, f.hostSource)
    }

    private fun addRecent(f: Flow) {
        val who = apps.labelFor(f.app).ifEmpty { f.app.substringAfterLast('.') }
        val text = "${clock.format(Date(f.startMs))} ${f.host ?: dstIp(f)}:${f.dstPort} $who".take(56)
        synchronized(recent) {
            val i = recent.indexOfFirst { it.first == f.id }
            if (i >= 0) recent[i] = f.id to text
            else {
                recent.addLast(f.id to text)
                while (recent.size > OverlayController.MAX_LINES) recent.removeFirst()
            }
        }
    }

    private fun emit(o: JSONObject, keep: Boolean = true) {
        server?.emit(o, keepInHistory = keep)
        if (keep) log?.event(o)
    }

    private fun dstIp(f: Flow): String {
        val ip = InetAddress.getByAddress(f.dst).hostAddress ?: "?"
        return if (ip == VIRTUAL_DNS4) upstreamDns.hostAddress ?: ip else ip   // mostriamo il DNS reale
    }

    private fun flowJson(ev: String, f: Flow): JSONObject = JSONObject()
        .put("ev", ev)
        .put("id", f.id)
        .put("ts", f.startMs / 1000)
        .put("ts_ms", f.startMs)
        .put("app", f.app)
        .put("app_label", apps.labelFor(f.app))
        .put("uid", f.uid)
        .put("proto", if (f.proto == Proto.TCP) "TCP" else "UDP")
        .put("ipver", f.ipVersion)
        .put("src_ip", InetAddress.getByAddress(f.src).hostAddress)
        .put("src_port", f.srcPort)
        .put("dst_ip", dstIp(f))
        .put("dst_port", f.dstPort)
        .put("host", f.host ?: JSONObject.NULL)
        .put("host_src", f.hostSource ?: JSONObject.NULL)

    // ------------------------------------------------------------- notifica

    private fun piFlags() = PendingIntent.FLAG_UPDATE_CURRENT or (if (Build.VERSION.SDK_INT >= 23) PendingIntent.FLAG_IMMUTABLE else 0)

    @Suppress("DEPRECATION")
    private fun builder(): Notification.Builder {
        val nm = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        return if (Build.VERSION.SDK_INT >= 26) {
            nm.createNotificationChannel(NotificationChannel(CHANNEL, Strings.t("notif_channel"), NotificationManager.IMPORTANCE_LOW))
            Notification.Builder(this, CHANNEL)
        } else Notification.Builder(this)
    }

    private fun goForeground() {
        val pi = PendingIntent.getActivity(this, 0, Intent(this, MainActivity::class.java), piFlags())
        val n = builder().setContentTitle(Strings.t("notif_title"))
            .setContentText(Strings.t("notif_text"))
            .setSmallIcon(android.R.drawable.ic_menu_view)
            .setContentIntent(pi)
            .setOngoing(true)
            .build()
        if (Build.VERSION.SDK_INT >= 34) startForeground(NOTIF_ID, n, ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE)
        else startForeground(NOTIF_ID, n)
    }

    private fun notifyStopped(reason: String) {
        try {
            val nm = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
            val pi = PendingIntent.getActivity(this, 1, Intent(this, MainActivity::class.java), piFlags())
            nm.notify(NOTIF_STOPPED, builder().setContentTitle(Strings.t("notif_stopped_title"))
                .setContentText(reason).setSmallIcon(android.R.drawable.ic_menu_info_details)
                .setContentIntent(pi).setAutoCancel(true).build())
        } catch (_: Exception) {}
    }

    @Suppress("DEPRECATION")
    private fun stopForegroundCompat() {
        if (Build.VERSION.SDK_INT >= 24) stopForeground(STOP_FOREGROUND_REMOVE) else stopForeground(true)
    }

    companion object {
        private const val TAG = "TVSnex"
        const val ACTION_START = "com.tvsnex.agent.START"
        const val ACTION_STOP = "com.tvsnex.agent.STOP"
        const val PORT = 8888
        private const val CHANNEL = "capture"
        private const val NOTIF_ID = 1
        private const val NOTIF_STOPPED = 2
        private const val VPN_ADDR4 = "10.215.173.1"
        private const val VIRTUAL_DNS4 = "10.215.173.2"
        private const val VPN_ADDR6 = "fd00:d501:5e00::1"
        private const val FALLBACK_DNS = "1.1.1.1"

        // Stato letto dalla UI
        @Volatile var isRunning = false
        @Volatile var activeConnections = 0
        @Volatile var lastError: String? = null
        @Volatile var startedAt = 0L
        @Volatile var logFile: String? = null
        val totalConnections = AtomicLong(0)
        @Volatile var currentServer: EventServer? = null
    }
}
