package com.tvsnex.agent

import android.content.Context
import java.util.Locale

/**
 * Testi dell'app nelle stesse 9 lingue del programma PC.
 *
 * La lingua arriva dal PC con `am start ... --es lang <codice>` (la GUI passa la lingua scelta in Config) e
 * viene salvata nelle SharedPreferences, così la usa anche il servizio (notifica). Senza indicazioni si
 * segue la lingua della TV, se è una di queste, altrimenti l'inglese.
 *
 * Ogni riga: it, en, de, fr, es, nl, pl, el, sq. "{0}" è un segnaposto.
 */
object Strings {
    val LANGS = listOf("it", "en", "de", "fr", "es", "nl", "pl", "el", "sq")
    private const val KEY = "lang"

    @Volatile var lang = Locale.getDefault().language.let { if (it in LANGS) it else "en" }
        private set

    fun load(ctx: Context) {
        val saved = Prefs.get(ctx).getString(KEY, null)
        if (saved != null && saved in LANGS) lang = saved
    }

    /** Imposta e salva la lingua. Ritorna true se è cambiata. */
    fun set(ctx: Context, code: String?): Boolean {
        if (code == null || code !in LANGS || code == lang) return false
        lang = code
        Prefs.get(ctx).edit().putString(KEY, code).apply()
        return true
    }

    fun t(key: String, vararg args: Any?): String {
        val row = TEXT[key] ?: return key
        var s = row.getOrNull(LANGS.indexOf(lang)).takeUnless { it.isNullOrEmpty() } ?: row[1]
        args.forEachIndexed { i, a -> s = s.replace("{$i}", a.toString()) }
        return s
    }

    private val TEXT: Map<String, Array<String>> = mapOf(
        "subtitle" to arrayOf("diagnostica di rete della TV", "TV network diagnostics", "Netzwerkdiagnose des Fernsehers",
            "diagnostic réseau de la TV", "diagnóstico de red de la TV", "netwerkdiagnose van de tv", "diagnostyka sieci telewizora",
            "διάγνωση δικτύου της τηλεόρασης", "diagnostikim i rrjetit të televizorit"),
        "warn_title" to arrayOf("Monitoraggio di rete", "Network monitoring", "Netzwerküberwachung", "Surveillance réseau",
            "Monitorización de red", "Netwerkmonitoring", "Monitorowanie sieci", "Παρακολούθηση δικτύου", "Monitorim i rrjetit"),
        "warn_active_title" to arrayOf("Monitoraggio di rete ATTIVO", "Network monitoring ACTIVE", "Netzwerküberwachung AKTIV",
            "Surveillance réseau ACTIVE", "Monitorización de red ACTIVA", "Netwerkmonitoring ACTIEF", "Monitorowanie sieci AKTYWNE",
            "Παρακολούθηση δικτύου ΕΝΕΡΓΗ", "Monitorimi i rrjetit AKTIV"),
        "warn_text" to arrayOf(
            "Quando il monitoraggio è attivo, tutte le connessioni di questa TV passano da una VPN locale (icona VPN con la chiave in basso a sinistra) e vengono registrate: ora, app (se rilevabile), dominio o IP e porta. Il contenuto non viene decifrato e il traffico esce normalmente dalla rete di casa. Il registro viene inviato al PC collegato con adb e salvato in un file sulla TV. Se il collegamento con il PC si interrompe, il monitoraggio si ferma e l'app si chiude.",
            "While monitoring is active, every connection of this TV goes through a local VPN (VPN key icon in the bottom-left corner) and is recorded: time, app (when it can be detected), domain or IP and port. Content is not decrypted and traffic leaves through your home network as usual. The log is sent to the PC connected with adb and saved to a file on the TV. If the link with the PC drops, monitoring stops and the app closes.",
            "Während die Überwachung aktiv ist, läuft jede Verbindung dieses Fernsehers über ein lokales VPN (VPN-Schlüsselsymbol unten links) und wird protokolliert: Uhrzeit, App (falls erkennbar), Domain oder IP und Port. Inhalte werden nicht entschlüsselt, der Datenverkehr geht wie gewohnt über dein Heimnetz. Das Protokoll wird an den per adb verbundenen PC gesendet und in einer Datei auf dem Fernseher gespeichert. Bricht die Verbindung zum PC ab, stoppt die Überwachung und die App wird geschlossen.",
            "Pendant la surveillance, chaque connexion de cette TV passe par un VPN local (icône VPN avec la clé en bas à gauche) et est enregistrée : heure, app (si détectable), domaine ou IP et port. Le contenu n'est pas déchiffré et le trafic sort normalement par le réseau de la maison. Le journal est envoyé au PC connecté avec adb et enregistré dans un fichier sur la TV. Si la liaison avec le PC se coupe, la surveillance s'arrête et l'app se ferme.",
            "Mientras la monitorización está activa, cada conexión de esta TV pasa por una VPN local (icono VPN con la llave abajo a la izquierda) y se registra: hora, app (si se puede detectar), dominio o IP y puerto. El contenido no se descifra y el tráfico sale normalmente por la red de casa. El registro se envía al PC conectado con adb y se guarda en un archivo en la TV. Si se corta la conexión con el PC, la monitorización se detiene y la app se cierra.",
            "Zolang de monitoring actief is, loopt elke verbinding van deze tv via een lokale VPN (VPN-sleutelpictogram linksonder) en wordt ze vastgelegd: tijd, app (indien herkenbaar), domein of IP en poort. De inhoud wordt niet ontsleuteld en het verkeer gaat gewoon via je thuisnetwerk. Het logboek gaat naar de pc die met adb is verbonden en wordt in een bestand op de tv bewaard. Valt de verbinding met de pc weg, dan stopt de monitoring en sluit de app.",
            "Gdy monitorowanie jest aktywne, każde połączenie tego telewizora przechodzi przez lokalny VPN (ikona VPN z kluczem w lewym dolnym rogu) i jest zapisywane: czas, aplikacja (jeśli da się ją rozpoznać), domena lub IP i port. Treść nie jest odszyfrowywana, a ruch wychodzi normalnie przez sieć domową. Dziennik trafia do komputera połączonego przez adb i jest zapisywany w pliku na telewizorze. Jeśli połączenie z komputerem zostanie przerwane, monitorowanie się zatrzyma, a aplikacja zamknie.",
            "Όσο η παρακολούθηση είναι ενεργή, κάθε σύνδεση αυτής της τηλεόρασης περνά από ένα τοπικό VPN (εικονίδιο VPN με κλειδί κάτω αριστερά) και καταγράφεται: ώρα, εφαρμογή (αν αναγνωρίζεται), τομέας ή IP και θύρα. Το περιεχόμενο δεν αποκρυπτογραφείται και η κίνηση βγαίνει κανονικά από το οικιακό δίκτυο. Το αρχείο καταγραφής στέλνεται στον υπολογιστή που συνδέεται με adb και αποθηκεύεται σε αρχείο στην τηλεόραση. Αν διακοπεί η σύνδεση με τον υπολογιστή, η παρακολούθηση σταματά και η εφαρμογή κλείνει.",
            "Kur monitorimi është aktiv, çdo lidhje e këtij televizori kalon nga një VPN lokale (ikona VPN me çelës poshtë majtas) dhe regjistrohet: ora, aplikacioni (nëse dallohet), domeni ose IP-ja dhe porta. Përmbajtja nuk deshifrohet dhe trafiku del normalisht nga rrjeti i shtëpisë. Regjistri dërgohet te PC-ja e lidhur me adb dhe ruhet në një skedar në televizor. Nëse lidhja me PC-në ndërpritet, monitorimi ndalet dhe aplikacioni mbyllet."),
        "status" to arrayOf("Stato", "Status", "Status", "État", "Estado", "Status", "Stan", "Κατάσταση", "Gjendja"),
        "running" to arrayOf("Monitoraggio attivo", "Monitoring active", "Überwachung aktiv", "Surveillance active", "Monitorización activa",
            "Monitoring actief", "Monitorowanie aktywne", "Παρακολούθηση ενεργή", "Monitorimi aktiv"),
        "stopped" to arrayOf("Monitoraggio fermo", "Monitoring stopped", "Überwachung gestoppt", "Surveillance arrêtée", "Monitorización detenida",
            "Monitoring gestopt", "Monitorowanie zatrzymane", "Η παρακολούθηση σταμάτησε", "Monitorimi i ndalur"),
        "connections" to arrayOf("Connessioni", "Connections", "Verbindungen", "Connexions", "Conexiones", "Verbindingen", "Połączenia",
            "Συνδέσεις", "Lidhje"),
        "total_open" to arrayOf("{0} totali · {1} aperte ora", "{0} total · {1} open now", "{0} gesamt · {1} jetzt offen",
            "{0} au total · {1} ouvertes", "{0} en total · {1} abiertas ahora", "{0} totaal · {1} nu open", "{0} łącznie · {1} otwartych teraz",
            "{0} συνολικά · {1} ανοιχτές τώρα", "{0} gjithsej · {1} të hapura tani"),
        "pc_on" to arrayOf("PC collegato", "PC connected", "PC verbunden", "PC connecté", "PC conectado", "Pc verbonden", "Komputer połączony",
            "Υπολογιστής συνδεδεμένος", "PC e lidhur"),
        "pc_off" to arrayOf("PC non collegato", "PC not connected", "PC nicht verbunden", "PC non connecté", "PC no conectado",
            "Pc niet verbonden", "Komputer niepołączony", "Υπολογιστής μη συνδεδεμένος", "PC e palidhur"),
        "pc_watchdog" to arrayOf("PC collegato · watchdog {0} s", "PC connected · watchdog {0} s", "PC verbunden · Watchdog {0} s",
            "PC connecté · watchdog {0} s", "PC conectado · watchdog {0} s", "Pc verbonden · watchdog {0} s", "Komputer połączony · watchdog {0} s",
            "Υπολογιστής συνδεδεμένος · watchdog {0} s", "PC e lidhur · watchdog {0} s"),
        "log_file" to arrayOf("Registro: {0}", "Log: {0}", "Protokoll: {0}", "Journal : {0}", "Registro: {0}", "Logboek: {0}", "Dziennik: {0}",
            "Αρχείο καταγραφής: {0}", "Regjistri: {0}"),
        "start" to arrayOf("Avvia monitoraggio", "Start monitoring", "Überwachung starten", "Démarrer la surveillance", "Iniciar monitorización",
            "Monitoring starten", "Uruchom monitorowanie", "Έναρξη παρακολούθησης", "Nis monitorimin"),
        "start_in" to arrayOf("Avvia ora ({0})", "Start now ({0})", "Jetzt starten ({0})", "Démarrer maintenant ({0})", "Iniciar ahora ({0})",
            "Nu starten ({0})", "Uruchom teraz ({0})", "Έναρξη τώρα ({0})", "Nis tani ({0})"),
        "stop" to arrayOf("Ferma monitoraggio", "Stop monitoring", "Überwachung beenden", "Arrêter la surveillance", "Detener monitorización",
            "Monitoring stoppen", "Zatrzymaj monitorowanie", "Διακοπή παρακολούθησης", "Ndalo monitorimin"),
        "cancel" to arrayOf("Annulla", "Cancel", "Abbrechen", "Annuler", "Cancelar", "Annuleren", "Anuluj", "Ακύρωση", "Anulo"),
        "overlay_btn" to arrayOf("Permesso overlay", "Overlay permission", "Overlay-Berechtigung", "Autorisation de superposition",
            "Permiso de superposición", "Overlay-toestemming", "Uprawnienie nakładki", "Άδεια επικάλυψης", "Leja e mbivendosjes"),
        "overlay_missing" to arrayOf(
            "Overlay non autorizzato: l'icona VPN in basso a sinistra non verrà mostrata. Dal PC: tvsnex.py install (oppure adb shell appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow).",
            "Overlay not allowed: the bottom-left VPN icon will not be shown. From the PC: tvsnex.py install (or adb shell appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow).",
            "Overlay nicht erlaubt: das VPN-Symbol unten links wird nicht angezeigt. Vom PC: tvsnex.py install (oder adb shell appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow).",
            "Superposition non autorisée : l'icône VPN en bas à gauche ne sera pas affichée. Depuis le PC : tvsnex.py install (ou adb shell appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow).",
            "Superposición no permitida: el icono VPN abajo a la izquierda no se mostrará. Desde el PC: tvsnex.py install (o adb shell appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow).",
            "Overlay niet toegestaan: het VPN-pictogram linksonder wordt niet getoond. Vanaf de pc: tvsnex.py install (of adb shell appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow).",
            "Nakładka niedozwolona: ikona VPN w lewym dolnym rogu nie będzie wyświetlana. Z komputera: tvsnex.py install (lub adb shell appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow).",
            "Η επικάλυψη δεν επιτρέπεται: το εικονίδιο VPN κάτω αριστερά δεν θα εμφανιστεί. Από τον υπολογιστή: tvsnex.py install (ή adb shell appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow).",
            "Mbivendosja nuk lejohet: ikona VPN poshtë majtas nuk do të shfaqet. Nga PC-ja: tvsnex.py install (ose adb shell appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow)."),
        "overlay_no_settings" to arrayOf(
            "Questa TV non ha la schermata per il permesso overlay: concedilo dal PC con adb (vedi sopra).",
            "This TV has no screen for the overlay permission: grant it from the PC with adb (see above).",
            "Dieser Fernseher hat keine Einstellung für die Overlay-Berechtigung: erteile sie vom PC mit adb (siehe oben).",
            "Cette TV n'a pas d'écran pour l'autorisation de superposition : accordez-la depuis le PC avec adb (voir ci-dessus).",
            "Esta TV no tiene la pantalla del permiso de superposición: concédelo desde el PC con adb (ver arriba).",
            "Deze tv heeft geen scherm voor de overlay-toestemming: geef die vanaf de pc met adb (zie hierboven).",
            "Ten telewizor nie ma ekranu uprawnienia nakładki: nadaj je z komputera przez adb (patrz wyżej).",
            "Αυτή η τηλεόραση δεν έχει οθόνη για την άδεια επικάλυψης: δώστε την από τον υπολογιστή με adb (δείτε παραπάνω).",
            "Ky televizor nuk ka ekranin për lejen e mbivendosjes: jepe nga PC-ja me adb (shih më lart)."),
        "err_consent_show" to arrayOf(
            "Questa TV non mostra la richiesta di consenso VPN ({0}). Dal PC: adb shell appops set com.tvsnex.agent ACTIVATE_VPN allow",
            "This TV does not show the VPN consent request ({0}). From the PC: adb shell appops set com.tvsnex.agent ACTIVATE_VPN allow",
            "Dieser Fernseher zeigt die VPN-Zustimmung nicht an ({0}). Vom PC: adb shell appops set com.tvsnex.agent ACTIVATE_VPN allow",
            "Cette TV n'affiche pas la demande d'accord VPN ({0}). Depuis le PC : adb shell appops set com.tvsnex.agent ACTIVATE_VPN allow",
            "Esta TV no muestra la solicitud de consentimiento VPN ({0}). Desde el PC: adb shell appops set com.tvsnex.agent ACTIVATE_VPN allow",
            "Deze tv toont het VPN-toestemmingsverzoek niet ({0}). Vanaf de pc: adb shell appops set com.tvsnex.agent ACTIVATE_VPN allow",
            "Ten telewizor nie pokazuje prośby o zgodę na VPN ({0}). Z komputera: adb shell appops set com.tvsnex.agent ACTIVATE_VPN allow",
            "Αυτή η τηλεόραση δεν δείχνει το αίτημα συναίνεσης VPN ({0}). Από τον υπολογιστή: adb shell appops set com.tvsnex.agent ACTIVATE_VPN allow",
            "Ky televizor nuk shfaq kërkesën për pëlqim VPN ({0}). Nga PC-ja: adb shell appops set com.tvsnex.agent ACTIVATE_VPN allow"),
        "err_consent_denied" to arrayOf("Consenso VPN rifiutato", "VPN consent denied", "VPN-Zustimmung verweigert", "Accord VPN refusé",
            "Consentimiento VPN rechazado", "VPN-toestemming geweigerd", "Odmowa zgody na VPN", "Η συναίνεση VPN απορρίφθηκε", "Pëlqimi VPN u refuzua"),
        "err_no_permission" to arrayOf("Permesso VPN non concesso", "VPN permission not granted", "VPN-Berechtigung nicht erteilt",
            "Autorisation VPN non accordée", "Permiso VPN no concedido", "VPN-toestemming niet verleend", "Nie nadano uprawnienia VPN",
            "Δεν δόθηκε άδεια VPN", "Leja VPN nuk u dha"),
        "err_pc_lost" to arrayOf("Fermato: collegamento con il PC interrotto", "Stopped: link with the PC lost",
            "Gestoppt: Verbindung zum PC unterbrochen", "Arrêté : liaison avec le PC perdue", "Detenido: conexión con el PC perdida",
            "Gestopt: verbinding met de pc verbroken", "Zatrzymano: utracono połączenie z komputerem",
            "Σταμάτησε: χάθηκε η σύνδεση με τον υπολογιστή", "U ndal: lidhja me PC-në u ndërpre"),
        "err_adb_off" to arrayOf("Fermato: debug adb disattivato", "Stopped: adb debugging turned off", "Gestoppt: adb-Debugging ausgeschaltet",
            "Arrêté : débogage adb désactivé", "Detenido: depuración adb desactivada", "Gestopt: adb-foutopsporing uitgeschakeld",
            "Zatrzymano: debugowanie adb wyłączone", "Σταμάτησε: ο εντοπισμός σφαλμάτων adb απενεργοποιήθηκε", "U ndal: korrigjimi adb u çaktivizua"),
        "err_revoked" to arrayOf("Fermato: la VPN è stata revocata o sostituita da un'altra", "Stopped: the VPN was revoked or replaced by another one",
            "Gestoppt: das VPN wurde widerrufen oder durch ein anderes ersetzt", "Arrêté : le VPN a été révoqué ou remplacé par un autre",
            "Detenido: la VPN fue revocada o sustituida por otra", "Gestopt: de VPN is ingetrokken of door een andere vervangen",
            "Zatrzymano: VPN został cofnięty lub zastąpiony innym", "Σταμάτησε: το VPN ανακλήθηκε ή αντικαταστάθηκε από άλλο",
            "U ndal: VPN-ja u revokua ose u zëvendësua nga një tjetër"),
        "err_internal" to arrayOf("Fermato per un errore interno: {0}", "Stopped by an internal error: {0}", "Gestoppt wegen eines internen Fehlers: {0}",
            "Arrêté par une erreur interne : {0}", "Detenido por un error interno: {0}", "Gestopt door een interne fout: {0}",
            "Zatrzymano z powodu błędu wewnętrznego: {0}", "Σταμάτησε λόγω εσωτερικού σφάλματος: {0}", "U ndal nga një gabim i brendshëm: {0}"),
        "app_root" to arrayOf("Sistema TV (root)", "TV system (root)", "Fernsehersystem (root)", "Système de la TV (root)", "Sistema de la TV (root)",
            "Tv-systeem (root)", "System telewizora (root)", "Σύστημα τηλεόρασης (root)", "Sistemi i televizorit (root)"),
        "app_system" to arrayOf("Sistema Android", "Android system", "Android-System", "Système Android", "Sistema Android", "Android-systeem",
            "System Android", "Σύστημα Android", "Sistemi Android"),
        "app_dns" to arrayOf("Resolver DNS di sistema", "System DNS resolver", "System-DNS-Resolver", "Résolveur DNS du système",
            "Resolutor DNS del sistema", "DNS-resolver van het systeem", "Systemowy resolver DNS", "Επιλυτής DNS συστήματος", "Zgjidhësi DNS i sistemit"),
        "err_crashed" to arrayOf("L'app si era chiusa per un errore ({0}): il monitoraggio è stato fermato.",
            "The app had crashed ({0}): monitoring was stopped.", "Die App war abgestürzt ({0}): die Überwachung wurde beendet.",
            "L'app s'était arrêtée sur une erreur ({0}) : la surveillance a été arrêtée.", "La app se cerró por un error ({0}): la monitorización se detuvo.",
            "De app was gecrasht ({0}): de monitoring is gestopt.", "Aplikacja uległa awarii ({0}): monitorowanie zostało zatrzymane.",
            "Η εφαρμογή είχε κλείσει λόγω σφάλματος ({0}): η παρακολούθηση σταμάτησε.", "Aplikacioni ishte rrëzuar ({0}): monitorimi u ndal."),
        "notif_channel" to arrayOf("Monitoraggio di rete", "Network monitoring", "Netzwerküberwachung", "Surveillance réseau", "Monitorización de red",
            "Netwerkmonitoring", "Monitorowanie sieci", "Παρακολούθηση δικτύου", "Monitorim i rrjetit"),
        "notif_title" to arrayOf("TVSnex: monitoraggio di rete attivo", "TVSnex: network monitoring active", "TVSnex: Netzwerküberwachung aktiv",
            "TVSnex : surveillance réseau active", "TVSnex: monitorización de red activa", "TVSnex: netwerkmonitoring actief",
            "TVSnex: monitorowanie sieci aktywne", "TVSnex: παρακολούθηση δικτύου ενεργή", "TVSnex: monitorimi i rrjetit aktiv"),
        "notif_text" to arrayOf("Le connessioni della TV vengono registrate", "The TV's connections are being recorded",
            "Die Verbindungen des Fernsehers werden protokolliert", "Les connexions de la TV sont enregistrées", "Se registran las conexiones de la TV",
            "De verbindingen van de tv worden vastgelegd", "Połączenia telewizora są zapisywane", "Οι συνδέσεις της τηλεόρασης καταγράφονται",
            "Lidhjet e televizorit po regjistrohen"),
        "notif_stopped_title" to arrayOf("TVSnex: monitoraggio fermato", "TVSnex: monitoring stopped", "TVSnex: Überwachung beendet",
            "TVSnex : surveillance arrêtée", "TVSnex: monitorización detenida", "TVSnex: monitoring gestopt", "TVSnex: monitorowanie zatrzymane",
            "TVSnex: η παρακολούθηση σταμάτησε", "TVSnex: monitorimi u ndal"),
    )
}
