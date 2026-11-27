# TVSnex

Diagnostica di rete per TV Android: mostra a quali server e domini si collega la TV
mentre la usi. Senza root: una **VPN locale** (stile PCAPdroid) riceve tutto il traffico,
ne registra i metadati e lo inoltra normalmente sulla rete di casa.

Derivato da [DroidSnex](../DroidSnex) (stesso autore, GPL-3.0): agent Android, stack di
rete in user space e interfaccia grafica del PC sono ripresi da lì e adattati alla TV.

Sul PC ci sono due modi di usarlo:
- **interfaccia grafica** (`python pc/gui.py`), la stessa di DroidSnex: liste fidate/non fidate,
  mappa, grafo, timeline, DNS, alert, sessioni e replay, report HTML, export CSV/JSON/pcapng,
  schermo della TV con scrcpy, e nel tab Config la **connessione alla TV via Wi-Fi**;
- **riga di comando** (`python pc/tvsnex.py ...`), descritta più sotto.

## Cosa fa

- App per **qualsiasi TV Android** (Android 5.0+, Google TV, box Android, Fire TV): compare
  nel launcher con banner e si usa con il telecomando.
- All'avvio mostra un **avviso** che il monitoraggio di rete è attivo.
- Il monitoraggio gira in un **servizio in foreground** con notifica e icona di sistema della VPN,
  anche mentre cambi canale o apri altre app.
- Sulla TV resta visibile solo una piccola **icona VPN** (chiave + "VPN") in basso a sinistra: non prende il
  focus e non copre le funzioni della TV. L'icona di sistema della VPN la posiziona la TV (barra di stato,
  spesso nascosta) e un'app non può spostarla: per questo TVSnex disegna la propria.
- **Avvio e stop dal PC**: dopo l'avviso l'app sulla TV si riduce da sola; lo stop arriva con un broadcast e
  non riapre l'app. Quando il monitoraggio finisce (Stop, PC perso, debug spento, crash) l'app sulla TV si chiude
  (resta installata). Stato e connessioni si guardano sul PC.
- **Registro** di ogni connessione (ora, app se rilevabile, dominio, IP, porta, protocollo):
  - inviato al PC in tempo reale (`adb forward`, porta 8888) e salvato in `pc/captures/`;
  - salvato anche sulla TV, scaricabile con adb.
- **Arresto automatico** (l'app resta installata): se il PC si scollega per più di 30 s,
  se il debug adb viene disattivato, se la VPN viene revocata o se l'app va in crash,
  il servizio si ferma, la VPN si chiude e l'icona sparisce.

## Requisiti sul PC

- Python 3.9+. Ambiente virtuale del progetto in `.venv`
  (in PyCharm: Settings > Python Interpreter > Add > Existing > `.venv\Scripts\python.exe`):
  ```
  py -3 -m venv .venv
  .venv\Scripts\activate
  pip install -r requirements.txt   # customtkinter e pillow, solo per l'interfaccia grafica
  ```
  Con il venv attivo: `python pc/gui.py` per l'interfaccia grafica, `python pc/tvsnex.py ...` per la riga di comando
  (che usa solo la libreria standard).
  Se in PyCharm apri la cartella `pc/` come progetto, va bene anche il venv `pc/.venv` con `pc/requirements.txt`
  (stesso contenuto del file nella radice).
- Android Platform Tools (`adb`): si usa quello scaricato nel tab Config della GUI (`pc/tools/platform-tools`),
  altrimenti quello dell'Android SDK (`%LOCALAPPDATA%\Android\Sdk\platform-tools`), di `ANDROID_HOME` o del PATH;
  da riga di comando anche `--adb <percorso>`. Meglio usarne sempre uno solo: due adb di versioni diverse si
  chiudono a vicenda il server e la connessione Wi-Fi alla TV va rifatta.
- Per compilare: Android SDK e un JDK **17 o 21** (Java 25 non è supportato da questa versione di Gradle).
  `tvsnex.py build` cerca da solo un JDK in `~/.jdks` o in Android Studio.

## Interfaccia grafica

```
python pc/gui.py
```

1. Al primo avvio scegli la lingua e accetta i termini d'uso.
2. Tab **Config > TV via Wi-Fi**: scrivi l'IP della TV (porta 5555 per il debug di rete) e premi **Connetti**;
   la prima volta conferma sulla TV "Consentire il debug?". Ci sono anche **Disconnetti**, **Accoppia**
   (debug wireless di Android 11+, con porta e codice mostrati dalla TV), **Da USB a Wi-Fi** (attiva
   `adb tcpip 5555` su una TV collegata col cavo e si collega via Wi-Fi) e **Connetti all'avvio del programma**.
3. **Start monitor**: installa l'agent se manca o è di un'altra versione, concede i permessi via adb, mostra
   l'avviso sulla TV per 5 s e avvia il monitoraggio. **Stop monitor** (o la chiusura del programma) lo ferma;
   l'app resta installata. Per toglierla: Config > Agent Android > **Disinstalla dalla TV**.
4. Se la TV ferma il monitoraggio da sola (PC perso per 30 s, debug spento, Stop dalla TV, crash) la GUI lo
   segnala e **non lo riavvia**: si riparte con Start.

La posizione sulla mappa si prende da Windows (Config > La tua posizione > **Da Windows (Wi-Fi/GPS)**, o il pulsante ⌖
della mappa), come in PCSnex: il PC sta nella stessa casa della TV, quindi è precisa di solito entro 100 m. Serve la
localizzazione di Windows attiva (Privacy e sicurezza > Posizione, anche per le app desktop). La mappa è tutta locale:
la base è inclusa, il livello città si scarica una volta da Config in `pc/data`.

Il manuale completo, in 9 lingue con schermate numerate, si apre dal pulsante **Manuale** (`pc/docs/manual/<lingua>/MANUAL.md`).
Le schermate si rifanno con `python pc/tools/make_manual.py` (finestre invisibili lette con PrintWindow: il desktop non
viene mai catturato; dati inventati). Per provare la GUI senza TV:
`python pc/tools/fake_agent.py --port 8899` e poi `python pc/gui.py --demo 127.0.0.1:8899`.
La configurazione sta in `pc/config.json` (contiene le eventuali chiavi API: è esclusa da git).

## Eseguibile Windows

```
pip install pyinstaller
python pc/tools/build_exe.py --apk
```

Crea `pc/dist/TVSnex.exe` (x64, file unico, con dentro l'APK dell'agent, i manuali e le licenze) e lo zip
`pc/dist/TVSnex-<versione>-win-x64.zip`. Configurazione, sessioni, catture e file scaricati (adb, scrcpy,
database, mappa) si creano accanto all'exe al primo uso e non fanno parte dell'eseguibile.

## Flusso adb da riga di comando

1. **Sulla TV** attiva le Opzioni sviluppatore (Impostazioni > Preferenze dispositivo > Info >
   premi 7 volte "Build") e poi **Debug USB** e/o **Debug di rete**.
2. Collega il PC:
   ```
   python pc/tvsnex.py connect 192.168.1.50     # debug di rete (porta 5555)
   python pc/tvsnex.py devices
   ```
   Al primo collegamento conferma sulla TV la richiesta "Consentire il debug?".
3. Compila e installa:
   ```
   python pc/tvsnex.py build
   python pc/tvsnex.py install
   ```
   `install` esegue `adb install -r -g` e poi concede via adb ciò che sulla TV richiederebbe il telecomando:
   `appops set com.tvsnex.agent ACTIVATE_VPN allow` (niente finestra di consenso VPN),
   `appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow` (overlay) e, su Android 13+, le notifiche.
4. Avvia e ascolta:
   ```
   python pc/tvsnex.py start
   ```
   Sulla TV compare l'avviso per 5 s (con il tasto Annulla), poi parte il monitoraggio. Il PC mostra
   le connessioni dal vivo e le salva in `pc/captures/tvsnex-*.csv` e `*.jsonl`.
   Opzioni: `--delay N`, `--foreground` (lascia aperta l'app sulla TV; di norma si riduce), `--watchdog N`, `--dns`, `--lang it|en`.
   **Ctrl+C** ferma il monitoraggio sulla TV.
5. Altri comandi:
   ```
   python pc/tvsnex.py stop       # ferma il monitoraggio
   python pc/tvsnex.py watch      # riascolta un monitoraggio già avviato
   python pc/tvsnex.py pull       # scarica i registri della TV in pc/logs/<data>/
   python pc/tvsnex.py logcat -d  # log Android dell'app (tag TVSnex)
   python pc/tvsnex.py status
   ```
6. Disinstallazione, quando vuoi tu:
   ```
   adb uninstall com.tvsnex.agent
   ```

Comandi adb equivalenti, senza il tool:
```
adb install -r -g TVSnex.apk
adb shell appops set com.tvsnex.agent ACTIVATE_VPN allow
adb shell appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow
adb shell am start -n com.tvsnex.agent/.MainActivity -a com.tvsnex.agent.START --ei delay 5 --ez background true
adb forward tcp:8888 tcp:8888          # poi leggi JSON-lines da 127.0.0.1:8888
adb shell am broadcast -n com.tvsnex.agent/.ControlReceiver -a com.tvsnex.agent.STOP
adb pull /sdcard/Android/data/com.tvsnex.agent/files/logs
```

## Registri

Sulla TV, in `/sdcard/Android/data/com.tvsnex.agent/files/logs/`:

| File | Contenuto |
|---|---|
| `connections-AAAAMMGG-hhmmss.csv` | una riga per connessione: `time,app,app_label,proto,domain,ip,port,domain_source` (le query DNS hanno `proto=DNS`) |
| `events-AAAAMMGG-hhmmss.jsonl` | tutti gli eventi dello stream, un JSON per riga |
| `crash-*.txt` | solo se l'app è andata in crash |

`domain_source` dice da dove viene il dominio: `sni` (TLS), `http` (header Host), `dns` (risposta DNS vista prima).
I file ruotano a 20 MB; sulla TV si tengono al massimo 300 MB.

Lo stream verso il PC ha lo stesso formato JSON-lines di DroidSnex (eventi `hello`, `status`, `conn`,
`update`, `close`, `dns`, `bytes`, `ping`), con in più `app_label` sugli eventi `conn`.

## Come si accorge che il PC è scollegato

L'app non vede direttamente adb. `tvsnex.py start/watch` si collega allo stream e chiede un **watchdog**:
l'agent manda un heartbeat ogni 5 s e, se per `--watchdog` secondi (predefinito 30) non c'è più nessun PC
collegato (cavo staccato, Wi-Fi giù, programma chiuso o crashato), il servizio si ferma da solo.
Il servizio si ferma anche se il debug adb viene disattivato nelle impostazioni della TV.

Con `start --no-watch` (solo registro su file) il watchdog resta spento: la perdita del collegamento
non si può rilevare e il monitoraggio si ferma solo con `tvsnex.py stop` o dalla TV.

## Limiti noti

- **Consenso VPN**: alcune TV non hanno la finestra di consenso VPN; `install` la evita con appops.
  Se appops non basta (es. Fire OS), la finestra si conferma col telecomando.
- **Overlay**: molte TV non hanno la schermata "mostra sopra altre app"; `install` lo concede con appops.
  Android nasconde gli overlay sopra alcune schermate di sistema (es. la stessa finestra di consenso VPN).
- **Domini**: con DNS privato (DoT) attivo le query DNS non si vedono e il dominio arriva solo dallo SNI;
  con Encrypted Client Hello si vede il nome pubblico del CDN; per QUIC (UDP 443) resta solo la cache DNS.
- **App "root"**: alcune app della TV non sono app Android ma programmi nativi del produttore. Sulla Philips,
  per esempio, RaiPlay gira nel browser della TV (`teatro_tv_browser`, `hbbtv_content_shell`) come root:
  Android vede solo l'utente 0 e TVSnex lo mostra come "Sistema TV (root)". Il dominio resta corretto.
- **App**: molte query DNS risultano fatte da `android.dns` (il resolver di sistema), non dall'app.
  Su Android 5-9 l'app si ricava da `/proc/net`, meno affidabile.
- **Standby**: quando la TV va in standby la rete si spegne e la cattura si interrompe.
- Con la VPN attiva l'adb via Wi-Fi di norma continua a funzionare (le connessioni in ingresso ad adbd non passano dalla VPN).

## Struttura

```
android/                              app Android (Kotlin, nessuna dipendenza esterna)
  app/src/main/java/com/tvsnex/agent/
    MainActivity.kt                   schermata TV: avviso, stato, Avvia/Ferma
    CaptureService.kt                 VpnService in foreground, watchdog, arresto automatico
    EventServer.kt                    stream JSON-lines su 127.0.0.1:8888      (da DroidSnex)
    ConnectionLog.kt                  registri CSV/JSONL sulla TV
    OverlayController.kt              icona VPN in basso a sinistra
    ControlReceiver.kt                stop dal PC senza aprire l'app (am broadcast)
    AppResolver.kt                    UID -> app                               (da DroidSnex)
    TvSnexApp.kt                      gestore dei crash
    Strings.kt                        testi it/en
    net/  Forwarder, Packet, Log      stack TCP/UDP in user space               (da DroidSnex)
    inspect/  Dns, HostSniffer        DNS, SNI TLS, Host HTTP                   (da DroidSnex)
  app/src/test/.../NetStackTest.kt    test JVM dello stack                     (da DroidSnex)
pc/
  gui.py                              interfaccia grafica                      (da DroidSnex)
  tvsnex.py                           riga di comando
  tvsnex/                             pacchetto Python
    gui/                              finestre, mappa, grafo, timeline...      (da DroidSnex)
    adb.py                            adb: USB, Wi-Fi (connect/pair/tcpip), agent
    stream.py, cli_stream.py          client dello stream (GUI / riga di comando)
    cli.py                            comandi di tvsnex.py
    i18n_tv.py                        testi nuovi di TVSnex (italiano/inglese)
  docs/manual/{it,en}/MANUAL.md       manuale aperto dal pulsante Manuale
  tools/fake_agent.py                 agent finto per provare la GUI senza TV  (da DroidSnex)
  tools/make_logo.py                  logo e icona                             (da DroidSnex)
  tools/make_android_icons.py         icona, banner TV e logo dell'app Android dal logo del PC
  tools/make_manual.py                schermate del manuale in background      (da PCSnex)
  tvsnex/pcloc.py                     posizione da Windows                     (da PCSnex)
```

Test dello stack di rete (senza TV): `cd android && gradlew testDebugUnitTest`.

## Licenza

GPL-3.0-or-later, come DroidSnex. Vedi `LICENSE` e `NOTICE`.
