package com.tvsnex.agent

import android.app.Activity
import android.content.ActivityNotFoundException
import android.content.Intent
import android.graphics.Typeface
import android.graphics.drawable.Drawable
import android.graphics.drawable.GradientDrawable
import android.graphics.drawable.StateListDrawable
import android.net.Uri
import android.net.VpnService
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.provider.Settings
import android.view.Gravity
import android.view.View
import android.widget.Button
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView

/**
 * Schermata principale, pensata per la TV e il telecomando (frecce + OK).
 * Costruita da codice con i soli componenti standard di Android: funziona su
 * qualsiasi TV Android da 5.0 in su, a qualsiasi risoluzione.
 *
 * Mostra sempre l'avviso che il monitoraggio di rete è (o sarà) attivo.
 *
 * Dal PC si pilota con:
 *   adb shell am start -n com.tvsnex.agent/.MainActivity -a com.tvsnex.agent.START
 *       [--ei delay 5] [--ez background true] [--es lang it|en]
 *   adb shell am start -n com.tvsnex.agent/.MainActivity -a com.tvsnex.agent.STOP
 *
 * Con START l'avviso resta a schermo per `delay` secondi (predefinito 5), con il
 * tasto Annulla a fuoco, poi il monitoraggio parte. `background` riporta la TV
 * all'app precedente dopo l'avvio.
 */
class MainActivity : Activity() {
    private lateinit var warnBox: LinearLayout
    private lateinit var warnTitle: TextView
    private lateinit var stateDot: TextView
    private lateinit var stateText: TextView
    private lateinit var counters: TextView
    private lateinit var pc: TextView
    private lateinit var logLine: TextView
    private lateinit var error: TextView
    private lateinit var overlayHint: TextView
    private lateinit var primary: Button
    private lateinit var cancel: Button
    private lateinit var overlayBtn: Button

    private val ui = Handler(Looper.getMainLooper())
    private var countdown = -1
    // dopo l'avvio l'app si riduce: sulla TV resta solo l'icona VPN (si disattiva con --ez background false)
    private var backgroundAfterStart = true
    private val refresher = object : Runnable {
        override fun run() { refresh(); ui.postDelayed(this, 500) }
    }
    private val tick = object : Runnable {
        override fun run() {
            if (countdown < 0) return
            if (countdown == 0) { countdown = -1; startCapture(); return }
            refresh()
            countdown--
            ui.postDelayed(this, 1000)
        }
    }

    private fun dp(v: Int) = (v * resources.displayMetrics.density).toInt()

    private fun box(fill: Int, stroke: Int = Theme.BORDER, radius: Int = 6, strokeDp: Int = 1) = GradientDrawable().apply {
        setColor(fill); cornerRadius = dp(radius).toFloat(); setStroke(dp(strokeDp), stroke)
    }

    private fun label(text: String, size: Float, color: Int, mono: Boolean = false, bold: Boolean = false) =
        TextView(this).apply {
            this.text = text; textSize = size; setTextColor(color)
            typeface = Typeface.create(if (mono) Typeface.MONOSPACE else Typeface.SANS_SERIF,
                if (bold) Typeface.BOLD else Typeface.NORMAL)
        }

    /** Pulsante per il telecomando: bordo e sfondo evidenti quando ha il focus. */
    private fun tvButton(onClick: () -> Unit) = Button(this).apply {
        isAllCaps = false; textSize = 16f; typeface = Typeface.DEFAULT_BOLD
        isFocusable = true; isFocusableInTouchMode = true
        setPadding(dp(22), 0, dp(22), 0)
        setTextColor(Theme.TEXT)
        if (Build.VERSION.SDK_INT >= 21) stateListAnimator = null
        background = StateListDrawable().apply {
            addState(intArrayOf(android.R.attr.state_focused), box(Theme.BTN, Theme.TEXT, strokeDp = 3) as Drawable)
            addState(intArrayOf(android.R.attr.state_pressed), box(Theme.BTN, Theme.TEXT, strokeDp = 3) as Drawable)
            addState(intArrayOf(), box(Theme.PANEL, Theme.BORDER) as Drawable)
        }
        setOnClickListener { onClick() }
    }

    private fun card(title: String? = null, stroke: Int = Theme.BORDER): LinearLayout {
        val c = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            background = box(Theme.PANEL, stroke)
            setPadding(dp(18), dp(14), dp(18), dp(16))
        }
        if (title != null) c.addView(label(title.uppercase(), 11f, Theme.TEXT_DIM, mono = true, bold = true))
        return c
    }

    private fun lp(top: Int = 12) = LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT,
        LinearLayout.LayoutParams.WRAP_CONTENT).apply { topMargin = dp(top) }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = Theme.BG
        window.navigationBarColor = Theme.BG
        Strings.load(this)
        Strings.set(this, intent?.getStringExtra(EXTRA_LANG))
        buildUi()
        if (Build.VERSION.SDK_INT >= 33) requestPermissions(arrayOf("android.permission.POST_NOTIFICATIONS"), 2)
        current = java.lang.ref.WeakReference(this)
        handleIntent(intent)
    }

    private fun buildUi() {
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(Theme.BG)
            // margini ampi: alcune TV tagliano i bordi (overscan)
            setPadding(dp(48), dp(27), dp(48), dp(27))
        }

        // --- intestazione
        val header = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER_VERTICAL }
        // stesso logo del programma PC (scritta "TVSnex", generata da pc/tools/make_android_icons.py)
        header.addView(ImageView(this).apply {
            setImageResource(R.drawable.logo_wordmark); adjustViewBounds = true
        }, LinearLayout.LayoutParams(LinearLayout.LayoutParams.WRAP_CONTENT, dp(30)))
        val ver = try { packageManager.getPackageInfo(packageName, 0).versionName } catch (_: Exception) { "" }
        header.addView(label("   v$ver · " + Strings.t("subtitle"), 13f, Theme.TEXT_DIM, mono = true))
        root.addView(header)

        // --- avviso (requisito: all'avvio si spiega che il monitoraggio è attivo)
        warnBox = card(stroke = Theme.WARN)
        warnTitle = label("", 18f, Theme.WARN, bold = true)
        warnBox.addView(warnTitle)
        warnBox.addView(label(Strings.t("warn_text"), 14f, Theme.TEXT_SOFT).apply {
            setPadding(0, dp(8), 0, 0); setLineSpacing(0f, 1.2f)
        })
        root.addView(warnBox, lp(18))

        // --- riga: stato + pulsanti
        val row = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        val st = card(Strings.t("status"))
        val stRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER_VERTICAL; setPadding(0, dp(8), 0, 0) }
        stateDot = label("●", 16f, Theme.TEXT_FAINT)
        stateText = label("", 20f, Theme.TEXT, bold = true).apply { setPadding(dp(8), 0, 0, 0) }
        stRow.addView(stateDot); stRow.addView(stateText)
        st.addView(stRow)
        counters = label("", 14f, Theme.TEXT_SOFT, mono = true).apply { setPadding(0, dp(6), 0, 0) }
        pc = label("", 13f, Theme.TEXT_SOFT, mono = true).apply { setPadding(0, dp(4), 0, 0) }
        logLine = label("", 12f, Theme.TEXT_DIM, mono = true).apply { setPadding(0, dp(4), 0, 0) }
        error = label("", 13f, Theme.ERR).apply { setPadding(0, dp(6), 0, 0) }
        st.addView(counters); st.addView(pc); st.addView(logLine); st.addView(error)
        row.addView(st, LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f))

        val buttons = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setPadding(dp(16), 0, 0, 0) }
        primary = tvButton { onPrimary() }
        cancel = tvButton { cancelCountdown() }.apply { text = Strings.t("cancel") }
        overlayBtn = tvButton { openOverlaySettings() }.apply { text = Strings.t("overlay_btn") }
        val blp = { LinearLayout.LayoutParams(dp(280), dp(52)).apply { bottomMargin = dp(10) } }
        buttons.addView(primary, blp()); buttons.addView(cancel, blp()); buttons.addView(overlayBtn, blp())
        row.addView(buttons)
        root.addView(row, lp(12))

        overlayHint = label(Strings.t("overlay_missing"), 12f, Theme.TEXT_DIM).apply { setPadding(0, dp(10), 0, 0) }
        root.addView(overlayHint)

        setContentView(ScrollView(this).apply { setBackgroundColor(Theme.BG); isFillViewport = true; addView(root) })
        refresh()
        primary.requestFocus()
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        setIntent(intent)
        if (Strings.set(this, intent.getStringExtra(EXTRA_LANG))) buildUi()
        handleIntent(intent)
    }

    private fun handleIntent(i: Intent?) {
        when (i?.action) {
            CaptureService.ACTION_START -> {
                backgroundAfterStart = i.getBooleanExtra(EXTRA_BACKGROUND, true)
                // Dopo un crash recente non si riparte da soli (Android può riaprire l'activity
                // con lo stesso intent START): il monitoraggio resta fermo finché non lo riavvii.
                val crash = Prefs.recentCrash(this)
                if (crash != null) { CaptureService.lastError = Strings.t("err_crashed", crash); refresh(); return }
                if (!CaptureService.isRunning) beginCountdown(i.getIntExtra(EXTRA_DELAY, DEFAULT_DELAY))
            }
            CaptureService.ACTION_STOP -> { cancelCountdown(); stopCapture() }
        }
        // l'intent è stato gestito: non va rieseguito se l'activity viene ricreata
        setIntent(Intent(this, MainActivity::class.java))
    }

    override fun onDestroy() {
        if (current?.get() === this) current = null
        ui.removeCallbacksAndMessages(null)
        super.onDestroy()
    }

    override fun onResume() { super.onResume(); ui.post(refresher) }
    override fun onPause() { super.onPause(); ui.removeCallbacks(refresher) }

    private fun beginCountdown(seconds: Int) {
        if (seconds <= 0) { startCapture(); return }
        countdown = seconds
        ui.removeCallbacks(tick); ui.post(tick)
        cancel.post { cancel.requestFocus() }
    }

    private fun cancelCountdown() {
        countdown = -1
        ui.removeCallbacks(tick)
        refresh()
        primary.requestFocus()
    }

    private fun onPrimary() {
        if (countdown >= 0) { countdown = -1; ui.removeCallbacks(tick); startCapture(); return }
        if (CaptureService.isRunning) stopCapture() else startCapture()
    }

    /**
     * VpnService.prepare() ritorna un Intent se serve il consenso dell'utente
     * (la finestra di sistema "Richiesta di connessione"), null se è già concesso
     * (anche tramite `appops set ... ACTIVATE_VPN allow` dal PC).
     */
    private fun startCapture() {
        Prefs.get(this).edit().remove(Prefs.CRASH_AT).apply()
        val consent = try { VpnService.prepare(this) } catch (e: Exception) {
            CaptureService.lastError = Strings.t("err_consent_show", e.javaClass.simpleName); refresh(); return
        }
        if (consent != null) {
            try {
                @Suppress("DEPRECATION") startActivityForResult(consent, REQ_VPN)
            } catch (e: ActivityNotFoundException) {
                // Alcune TV non hanno la finestra di consenso VPN
                CaptureService.lastError = Strings.t("err_consent_show", "ActivityNotFound")
            } catch (e: Exception) {
                CaptureService.lastError = Strings.t("err_consent_show", e.javaClass.simpleName)
            }
        } else {
            onVpnResult(RESULT_OK)
        }
        refresh()
    }

    @Deprecated("API Activity classica")
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        if (requestCode == REQ_VPN) onVpnResult(resultCode)
    }

    private fun onVpnResult(resultCode: Int) {
        if (resultCode == RESULT_OK) {
            CaptureService.lastError = null
            val svc = Intent(this, CaptureService::class.java).setAction(CaptureService.ACTION_START)
            if (Build.VERSION.SDK_INT >= 26) startForegroundService(svc) else startService(svc)
            // l'app va in background (sulla TV resta solo l'icona VPN); con il telecomando la si riapre dal launcher
            if (backgroundAfterStart) ui.postDelayed({ if (CaptureService.isRunning) moveTaskToBack(true) }, 1500)
        } else {
            CaptureService.lastError = Strings.t("err_consent_denied")
        }
        refresh()
    }

    private fun stopCapture() {
        if (!CaptureService.isRunning) return
        startService(Intent(this, CaptureService::class.java).setAction(CaptureService.ACTION_STOP))
    }

    private fun openOverlaySettings() {
        if (Build.VERSION.SDK_INT < 23) return
        val intents = listOf(
            Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, Uri.parse("package:$packageName")),
            Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION),
        )
        for (i in intents) {
            try { startActivity(i); return } catch (_: Exception) {}
        }
        overlayHint.text = Strings.t("overlay_missing") + "\n" + Strings.t("overlay_no_settings")
    }

    private fun refresh() {
        val running = CaptureService.isRunning
        warnTitle.text = "⚠  " + Strings.t(if (running) "warn_active_title" else "warn_title")
        stateDot.setTextColor(if (running) Theme.OK else Theme.TEXT_FAINT)
        stateText.text = Strings.t(if (running) "running" else "stopped")
        counters.text = Strings.t("total_open", CaptureService.totalConnections.get(), CaptureService.activeConnections)
        val srv = CaptureService.currentServer
        val clients = srv?.clientCount ?: 0
        pc.text = when {
            clients > 0 && (srv?.watchdogSec ?: 0) > 0 -> Strings.t("pc_watchdog", srv!!.watchdogSec)
            clients > 0 -> Strings.t("pc_on")
            else -> Strings.t("pc_off")
        } + "  ·  127.0.0.1:${CaptureService.PORT}"
        pc.setTextColor(if (clients > 0) Theme.OK else Theme.TEXT_SOFT)
        logLine.text = CaptureService.logFile?.let { Strings.t("log_file", it) } ?: ""
        logLine.visibility = if (running && CaptureService.logFile != null) View.VISIBLE else View.GONE
        val err = CaptureService.lastError
        error.text = err ?: ""
        error.visibility = if (err == null) View.GONE else View.VISIBLE

        primary.text = when {
            countdown >= 0 -> Strings.t("start_in", countdown)
            running -> Strings.t("stop")
            else -> Strings.t("start")
        }
        primary.setTextColor(if (running && countdown < 0) Theme.ERR else Theme.TEXT)
        cancel.visibility = if (countdown >= 0) View.VISIBLE else View.GONE
        val canDraw = OverlayController.canDraw(this)
        overlayBtn.visibility = if (canDraw) View.GONE else View.VISIBLE
        overlayHint.visibility = if (canDraw) View.GONE else View.VISIBLE
    }

    companion object {
        private const val REQ_VPN = 1
        private const val DEFAULT_DELAY = 5
        const val EXTRA_LANG = "lang"
        const val EXTRA_DELAY = "delay"
        const val EXTRA_BACKGROUND = "background"

        @Volatile private var current: java.lang.ref.WeakReference<MainActivity>? = null

        /** Chiude la schermata dell'app (anche se è in background) e la toglie dalle app recenti. */
        fun closeIfOpen() {
            val a = current?.get() ?: return
            a.runOnUiThread { a.finishAndRemoveTask() }
        }
    }
}

/** Palette ripresa da DroidSnex (tema scuro). */
object Theme {
    const val BG = 0xFF07090C.toInt()
    const val PANEL = 0xFF0D1117.toInt()
    const val BORDER = 0xFF1C2530.toInt()
    const val TEXT = 0xFFD5DDE6.toInt()
    const val TEXT_SOFT = 0xFFAAB6C3.toInt()
    const val TEXT_DIM = 0xFF6E7B89.toInt()
    const val TEXT_FAINT = 0xFF3E4955.toInt()
    const val BTN = 0xFF4A63B5.toInt()
    const val OK = 0xFF34D399.toInt()
    const val WARN = 0xFFFBBF24.toInt()
    const val ERR = 0xFFF87171.toInt()
}
