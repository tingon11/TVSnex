# TVSnex — Manuale utente

TVSnex mostra, in tempo reale, verso quali server si collega una TV Android mentre la usi: quale app, quale dominio, quale IP, in che paese, con quanto traffico. La TV si collega al PC con adb, via Wi-Fi o via USB. Sulla TV gira una piccola app (l'*agent*) che crea una VPN locale e legge solo i metadati delle connessioni: il contenuto del traffico non viene decifrato (nessun MITM). Durante il monitoraggio sulla TV resta visibile solo una piccola icona VPN in basso a sinistra; tutto il resto si guarda sul PC.

I numeri arancioni sulle immagini corrispondono agli elenchi numerati del testo.

## Indice

1. [Prima di iniziare](#1-prima-di-iniziare)
2. [Attivare il debug sulla TV](#2-attivare-il-debug-sulla-tv)
3. [Primo avvio: lingua e termini d'uso](#3-primo-avvio-lingua-e-termini-duso)
4. [Collegare la TV](#4-collegare-la-tv)
5. [Le altre impostazioni di Config](#5-le-altre-impostazioni-di-config)
6. [La finestra principale](#6-la-finestra-principale)
7. [Avviare e fermare il monitor](#7-avviare-e-fermare-il-monitor)
8. [Untrusted e Trusted](#8-untrusted-e-trusted)
9. [La scala di pericolosità](#9-la-scala-di-pericolosità)
10. [Dettagli e Dettaglio IP](#10-dettagli-e-dettaglio-ip)
11. [Mappa](#11-mappa)
12. [Grafo](#12-grafo)
13. [Timeline](#13-timeline)
14. [DNS](#14-dns)
15. [Alert](#15-alert)
16. [Schermo della TV](#16-schermo-della-tv)
17. [Sessioni, replay, segnalibri ed export](#17-sessioni-replay-segnalibri-ed-export)
18. [I registri salvati sulla TV](#18-i-registri-salvati-sulla-tv)
19. [Info e licenze](#19-info-e-licenze)
20. [Problemi frequenti](#20-problemi-frequenti)

---

## 1. Prima di iniziare

Ti servono:

- un PC Windows con TVSnex, sulla stessa rete di casa della TV (Wi-Fi o cavo di rete);
- una TV Android (Android TV, Google TV o un box Android, Android 5.0 o successivo);
- sulla TV, il **debug** attivo (vedi il [capitolo 2](#2-attivare-il-debug-sulla-tv)).

TVSnex non installa nulla nel sistema. Usa adb dalla propria cartella `tools` (scaricabile dal tab Config) oppure quello dell'Android SDK, se è già sul PC.

## 2. Attivare il debug sulla TV

Il debug si attiva una volta sola, con il telecomando. I nomi delle voci cambiano un po' da marca a marca; qui sotto ci sono i percorsi più comuni.

**Sbloccare le Opzioni sviluppatore**

1. Apri **Impostazioni** (l'ingranaggio in alto a destra della schermata iniziale, oppure il tasto impostazioni del telecomando).
2. Vai in **Preferenze dispositivo › Info** (su Google TV: **Sistema › Info**).
3. Scendi fino a **Build** (o *Build del sistema operativo Android TV*) e premi **OK** sette volte di seguito. Compare il messaggio *Ora sei uno sviluppatore*.
4. Torna indietro: in **Preferenze dispositivo** (o **Sistema**) ora c'è la voce **Opzioni sviluppatore**.

**Attivare il debug**

In **Opzioni sviluppatore** attiva:

- **Debug USB** — serve sempre, anche per il collegamento via Wi-Fi su molte TV;
- **Debug di rete** (o **Debug ADB tramite rete**) — per collegarti via Wi-Fi sulla porta 5555;
- in alternativa, sulle TV con Android 11 o successivo, **Debug wireless**: la TV mostra un indirizzo IP con una porta e, con *Accoppia dispositivo con codice di accoppiamento*, una seconda porta e un codice a 6 cifre.

**Trovare l'IP della TV**

**Impostazioni › Rete e Internet** (o **Rete**): scegli la rete a cui è collegata la TV; l'indirizzo IP è nella pagina dei dettagli (per esempio `192.168.1.50`). Su molte TV è anche in **Preferenze dispositivo › Info › Stato**.

**Fire TV (Amazon)**: **Impostazioni › My Fire TV › Info**, premi sette volte sul nome del dispositivo; poi **Opzioni sviluppatore › Debug ADB** attivo.

Al primo collegamento la TV chiede **"Consentire il debug?"** (o *Consentire debug USB?*): spunta **Consenti sempre da questo computer** e conferma con il telecomando. Se non lo confermi, TVSnex vede la TV come *non autorizzata*.

Quando non usi più TVSnex puoi spegnere il debug dallo stesso menu: l'agent sulla TV si ferma da solo appena il debug viene disattivato.

## 3. Primo avvio: lingua e termini d'uso

Alla prima apertura compare una finestra che non si può chiudere né spostare dietro alle altre.

![Scelta della lingua](01-language.png)

1. **Scegli la lingua** tra italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά e Shqip. Vale per tutto il programma e per l'app sulla TV (viene passata a ogni Start); si cambia più tardi nel tab Config.

![Termini d'uso](02-terms.png)

1. **Leggi i termini d'uso**, nella lingua scelta.
2. **Accetto** si attiva solo dopo aver fatto scorrere il testo fino in fondo. **Rifiuto** chiude il programma.

L'accettazione viene salvata: la finestra ricompare solo se i termini cambiano versione.

## 4. Collegare la TV

Il collegamento si fa nel tab **Config**, riquadro **TV via Wi-Fi · adb**.

![Collegare la TV via Wi-Fi](13-config-wifi.png)

1. **IP DELLA TV**: l'indirizzo trovato nel [capitolo 2](#2-attivare-il-debug-sulla-tv).
2. **PORTA**: 5555 per il *Debug di rete*; con il *Debug wireless* la porta mostrata dalla TV.
3. **Connetti** collega la TV. La prima volta conferma sulla TV *"Consentire il debug?"*. Nell'intestazione, menu **DISPOSITIVO**, compare la TV.
4. **Disconnetti** chiude il collegamento (a monitor fermo).
5. **Da USB a Wi-Fi**: se la TV è collegata con un cavo USB, legge il suo IP, attiva il debug di rete sulla porta 5555 e si collega via Wi-Fi; poi puoi staccare il cavo.
6. **Accoppia** (Debug wireless di Android 11+): scrivi la **porta** e il **codice** che la TV mostra in *Accoppia dispositivo con codice di accoppiamento*, premi Accoppia e poi **Connetti** con la porta del debug wireless (non quella di accoppiamento).
7. **Connetti all'avvio del programma**: ricollega la TV ogni volta che apri TVSnex.

Il collegamento si può fare anche con il cavo USB, se la TV ha una porta USB adatta al debug: collegala e premi **F5** (o ↻ accanto al menu DISPOSITIVO).

## 5. Le altre impostazioni di Config

Ogni download si fa solo quando premi il pulsante e si può interrompere con **Interrompi**. Dopo il download tutto funziona senza rete.

- **ADB · Android Platform Tools** — **Scarica / aggiorna da Google** mette adb nella cartella `tools` del programma. Se non c'è, TVSnex usa quello dell'Android SDK.
- **Schermo della TV · scrcpy** — **Scarica / aggiorna da GitHub** scarica scrcpy, per il pulsante [Schermo della TV](#16-schermo-della-tv).

![Posizione, database e mappa](14-config-position.png)

1. **⌖ Da Windows (Wi-Fi/GPS)**: la posizione più precisa. Usa il servizio di localizzazione di Windows di questo PC, che sta nella stessa casa della TV (di solito entro 100 m). Serve che in *Impostazioni di Windows › Privacy e sicurezza › Posizione* siano attivi i servizi di localizzazione e l'accesso per le app desktop. Al primo avvio TVSnex la chiede da solo; il pulsante **⌖** della mappa fa lo stesso.
2. **LATITUDINE, LONGITUDINE e NOME**: inseriscili a mano e premi **Salva posizione**, oppure fai clic destro sulla mappa › **Imposta qui la mia posizione**. **Rileva dal mio IP pubblico** è solo indicativo: può sbagliare di decine di chilometri.
3. **Database città degli IP**: **Scarica / aggiorna** (DB-IP City Lite, ~60 MB) oppure **Scegli file .mmdb…**. Serve per disegnare le destinazioni sulla mappa.
4. **Scarica mappa**: la mappa a livello città (Natural Earth 1:10m), scaricata una volta in `pc/data` e disegnata dal programma, senza tile da internet. Senza, si vede la mappa base inclusa.
5. **Mappa scura** cambia i colori della mappa.

Più sotto: **Organizzazioni degli IP** (DB-IP ASN Lite, per il Grafo e la colonna Org / ASN), **Liste di reputazione** (tracker, malware, Tor), **Dettaglio IP · range cloud** e le **chiavi API** facoltative (VirusTotal, AbuseIPDB, Shodan, ipinfo.io), salvate solo sul PC.

![Agent, lingua e aggiornamenti](15-config-agent.png)

1. **APK**: l'app da installare sulla TV. Vuoto = quella predefinita (`TVSnex.apk` nella cartella del progetto); **Sfoglia…** per sceglierne un'altra, poi **Salva**.
2. **Installa ora**: installa subito l'app sulla TV e concede via adb i permessi (VPN pre-autorizzata, overlay per l'icona, notifiche). Di solito non serve: lo fa Start.
3. **Disinstalla dalla TV**: toglie l'app dalla TV, dopo una conferma. TVSnex non la disinstalla mai da solo.
4. **Lingua**: la lingua del programma e dell'app sulla TV.

**Aggiornamenti › Controlla aggiornamenti** verifica, solo quando lo premi, se c'è una versione nuova; non scarica e non installa niente.

## 6. La finestra principale

![Finestra principale](03-main.png)

1. **DISPOSITIVO**: la TV collegata (↻ o **F5** aggiornano l'elenco). A destra, lo stato del monitor e il tipo di collegamento (Wi-Fi o USB).
2. **▶ Start monitor** avvia il monitor; a monitor attivo diventa **■ Stop monitor**. A monitor fermo sotto compare **🗑 Pulisci tutto**; a monitor attivo **🔖 Segnalibro**.
3. **📺 Schermo della TV** mostra lo schermo della TV sul PC (vedi [capitolo 16](#16-schermo-della-tv)).
4. **Dati:** **Esporta CSV · JSON · pcapng**, **Report HTML**, **Apri cartella export**.
5. **📖 Manuale** apre questo manuale. La casella di ricerca (**Ctrl+F**) evidenzia le occorrenze: **Invio** o **F3** la successiva, **Maiusc+Invio** la precedente.
6. **Opzioni:** **Nascondi query DNS**, **Reverse DNS degli IP**, **Pausa vista** (congela le liste; i dati continuano ad arrivare).
7. **Stato:** le spie ADB, DEVICE, AGENT, VPN e STREAM, verdi quando quella parte funziona.
8. **Contatori:** Connessioni, Destinazioni, Non fidate, Fidate, Traffico al secondo.
9. **Tab:** Config, Untrusted, Trusted, Mappa, Grafo, Timeline, DNS, Alert, Sessioni.
10. **Filtra dominio, IP o app** (**Ctrl+F**) e il menu **ORDINA**.
11. **Dettagli** della riga selezionata, con il pulsante **Dettaglio IP**.
12. **Log** con i messaggi del programma.

## 7. Avviare e fermare il monitor

1. Collega la TV ([capitolo 4](#4-collegare-la-tv)): il menu DISPOSITIVO mostra il suo modello.
2. Premi **▶ Start monitor**. TVSnex installa l'app sulla TV se manca o è di un'altra versione, le concede i permessi e la avvia.
3. Sulla TV compare per 5 secondi l'**avviso** che il monitoraggio di rete sta per partire, con il pulsante **Annulla**. Poi parte la VPN locale, l'app si riduce da sola e sulla TV resta solo la piccola **icona VPN in basso a sinistra** (più la notifica).
4. Quando le spie di Stato sono verdi, le connessioni arrivano nelle liste. Usa la TV come sempre: cambia canale, apri le app.
5. Premi **■ Stop monitor** per finire: il monitoraggio si ferma, l'icona sparisce e l'app sulla TV si chiude. **L'app resta installata.** La sessione viene salvata nel tab Sessioni.

Il monitoraggio si ferma da solo, e l'app sulla TV si chiude, anche se:

- il collegamento con il PC si interrompe per più di 30 secondi (Wi-Fi giù, PC spento, programma chiuso di colpo);
- il debug viene disattivato sulla TV;
- la VPN viene revocata o un'altra VPN prende il suo posto;
- l'app va in crash.

TVSnex **non lo riavvia mai da solo**: lo scrive nel Log (*Monitor fermato dalla TV*) e aspetta che premi di nuovo Start. Anche chiudendo il programma il monitoraggio sulla TV viene fermato.

## 8. Untrusted e Trusted

Ogni destinazione (un dominio, o un IP quando il nome non è noto) sta in una delle due liste: **Untrusted** (non fidate; ogni nuova destinazione parte da qui) e **Trusted** (quelle che hai segnato come fidate).

![Destinazioni non fidate](04-untrusted.png)

1. **✓ TRUST** sposta la destinazione nella lista Trusted.
2. **Destinazione**: il dominio (dal TLS, dall'HTTP o dal DNS) o l'IP. Il colore indica la pericolosità ([capitolo 9](#9-la-scala-di-pericolosità)).
3. **App**: l'app della TV che si è collegata. *Sistema TV (root)* sono programmi nativi della TV (per esempio il browser della TV o l'HbbTV), *Resolver DNS di sistema* sono le query DNS di Android.
4. **Rep.**: badge *tracker*, *malware* o *tor* dalle liste di reputazione.

Le altre colonne: IP risolti, Porte, Conn, Traffico, Prima e Ultima, Org / ASN. Clic sul titolo di una colonna per ordinare.

![Destinazioni fidate](05-trusted.png)

1. **✕ UNTRUST** riporta la destinazione tra le non fidate.
2. **✕ Untrust tutti** le riporta tutte, dopo una conferma (non si può annullare).

L'elenco delle fidate viene salvato e vale anche per le sessioni successive.

## 9. La scala di pericolosità

Nella lista Untrusted ogni riga ha un colore. TVSnex somma dei punti per ogni segnale:

| Segnale | Punti |
|---|---|
| solo IP, nessun nome | +1 |
| organizzazione sconosciuta (IP non presente nel database ASN) | +1 |
| paese diverso dal tuo | +1 |
| DNS cifrato (DoH/DoT) | +1 |
| porta insolita (non 80, 443, 53…) | +2 |
| provider VPN (indicativo) | +3 |
| tracker / pubblicità in lista | +4 |
| nodo di uscita Tor | +4 |
| malware in lista | +5 |

I segnali generici arrivano al massimo a 3 punti; fucsia e viola si raggiungono solo con le liste di reputazione:

**0 bianco · 1 giallo · 2 arancio · 3 rosso · 4 fucsia · 5 viola**

Nel riquadro Dettagli la riga *pericolosità* spiega quali segnali hanno contribuito.

## 10. Dettagli e Dettaglio IP

Seleziona una riga: il riquadro **Dettagli** mostra se la destinazione è fidata, le connessioni (e quante sono aperte), protocolli, porte, gli IP con la fonte del nome, la pericolosità e le ultime connessioni. **Dettaglio IP** apre una finestra con tutto ciò che si può sapere sull'IP.

![Dettaglio IP](06-ip-detail.png)

1. Le informazioni raccolte: domini visti su questo IP, PTR (reverse DNS), range cloud (AWS, Google, Azure, Cloudflare…), RDAP / WHOIS, certificato TLS (solo con *contatto attivo* permesso in Config) e i servizi con chiave API, se configurati.
2. **Salva dettaglio** salva il risultato in un file di testo. **Aggiorna** ripete la raccolta.

PTR, domini, liste cloud e RDAP non contattano l'IP; il certificato TLS invece sì (il PC si collega all'IP).

## 11. Mappa

![Mappa](07-map.png)

La TV è disegnata nella tua posizione; da lì parte una linea verso la città di ogni destinazione: **verde** se fidata, colorata secondo la pericolosità se non fidata. Lo spessore cresce con il traffico; i puntini colorati sono il traffico in uscita, quelli bianchi quello in entrata.

1. **Legenda**: conteggi, scala di pericolosità e velocità del traffico.
2. **+ / −** zoom (anche con la rotella; trascina per spostare, doppio clic per avvicinare).
3. **⌖** chiede a Windows la tua posizione attuale e ci porta la mappa. **⌂** torna sulla tua posizione, **◯** mostra il mondo intero.
4. **◐** colora gli stati in base al traffico scambiato.
5. **Tutte / Fidate / Non fidate**: quali destinazioni disegnare.
6. **✦ Solo connessioni nuove**: da quel momento mostra solo le connessioni che nascono dopo.
7. **App sulla mappa**: scegli quali app mostrare (**Mostra tutte**, **Nascondi tutte**).

Clic su una linea o su un punto: i dettagli della destinazione. Le destinazioni vicine sono raggruppate in una pallina con il numero di IP. Clic destro › **Imposta qui la mia posizione**. **⧉** stacca la mappa in una finestra separata.

## 12. Grafo

![Grafo](08-graph.png)

Il grafo mostra chi parla con chi: **TV → app → organizzazione (ASN) → destinazione**.

1. **Legenda** e suggerimenti: clic per evidenziare un nodo e i vicini, doppio clic su un'app o un'organizzazione per richiudere o riaprire il ramo, trascina i nodi, rotella per lo zoom.
2. **Layout**: **Gerarchico** (predefinito), **Organico**, **Circolare**, **Griglia**.

Sui collegamenti scorrono gli impulsi del traffico come sulla mappa. Per vedere le organizzazioni serve il database ASN (Config).

## 13. Timeline

![Timeline](09-timeline.png)

I byte al secondo di ogni app nel tempo: sopra l'asse il traffico in entrata (↓), sotto quello in uscita (↑). Si vede subito quale app scarica (lo streaming) e quale parla in background. Scegli la finestra (**2, 5, 15 o 30 min**); clic su una voce della legenda per nascondere o mostrare un'app; passa il mouse per leggere i valori.

## 14. DNS

![Query DNS](10-dns.png)

1. **App** che ha fatto la query. Molte risultano fatte dal *Resolver DNS di sistema* di Android, non dall'app.
2. **Dominio** cercato, con tipo (A, AAAA, HTTPS…) e risposte.
3. **Esito** e tempo di risposta.

Con il DNS privato (DoT) attivo sulla TV le query non si vedono: il dominio arriva comunque dal TLS (SNI). **Svuota** cancella l'elenco.

## 15. Alert

![Alert](11-alerts.png)

1. **Tipo**: nuova destinazione non fidata, nuovo paese, porta insolita, tracker/malware, Tor/VPN, DNS cifrato.
2. **Dettaglio** dell'evento (con App, Destinazione, IP e Porta nelle altre colonne).
3. **Svuota** cancella l'elenco.

## 16. Schermo della TV

**📺 Schermo della TV** mostra lo schermo della TV sul PC e permette di comandarla con mouse e tastiera, usando scrcpy (scaricalo prima da Config). Funziona anche via Wi-Fi. I pulsanti in alto inviano i tasti Android: indietro, home, app recenti, accensione, volume. Su alcune TV i contenuti protetti delle app di streaming appaiono neri. Premi di nuovo il pulsante (**Chiudi schermo**) per chiuderla.

## 17. Sessioni, replay, segnalibri ed export

Ogni monitoraggio, da Start a Stop, viene salvato come **sessione**.

![Sessioni](12-sessions.png)

1. **TV e sessioni**: le sessioni salvate, raggruppate per TV, con inizio, durata, connessioni, non fidate, alert e replay. Selezionane una: a destra compare il dettaglio.
2. **Confronta**: seleziona due sessioni con **Ctrl+clic** e premi Confronta: destinazioni in comune, nuove e scomparse, nuove app, nuovi paesi.
3. **▶ Rivedi** (a monitor fermo): tutte le viste ripercorrono la sessione come dal vivo. Nella barra in basso: play/pausa, velocità 1x/10x/60x, il cursore del tempo con i segnalibri e **■ Esci dal replay**.
4. **Report** crea il report HTML della sessione selezionata e lo apre nel browser (per un PDF: *Stampa › Salva come PDF*).

**🔖 Segnalibro** (a monitor attivo) segna un momento con una nota, per esempio "ho aperto Netflix", e uno screenshot della TV.

**Esporta CSV · JSON · pcapng** salva le connessioni della sessione (pcapng si apre con Wireshark, con i soli metadati). **🗑 Pulisci tutto**, a monitor fermo, cancella i dati della sessione corrente; le sessioni salvate e l'elenco delle fidate restano.

Mappa, Grafo, Dettagli e App sulla mappa hanno il pulsante **⧉**: il pannello si stacca in una finestra a parte (per esempio su un secondo monitor). **⇲ Riaggancia** lo rimette al suo posto.

## 18. I registri salvati sulla TV

L'app salva anche sulla TV, in `/sdcard/Android/data/com.tvsnex.agent/files/logs/`:

- `connections-AAAAMMGG-hhmmss.csv` — una riga per connessione: ora, app, nome dell'app, protocollo, dominio, IP, porta, fonte del dominio;
- `events-AAAAMMGG-hhmmss.jsonl` — tutti gli eventi, uno per riga.

Si scaricano sul PC con la riga di comando: `python pc/tvsnex.py pull` (in `pc/logs/`). I file ruotano a 20 MB e sulla TV si tengono al massimo 300 MB; disinstallando l'app vengono cancellati.

## 19. Info e licenze

Clic su **Info e licenze** nella barra in basso: versione, autore, licenza (GPL-3.0), dati e componenti di terze parti con le loro licenze, e i **Termini d'uso**.

![Info e licenze](16-about.png)

## 20. Problemi frequenti

| Messaggio | Cosa fare |
|---|---|
| Nessuna TV collegata | Config › TV via Wi-Fi › Connetti, con il debug attivo sulla TV ([capitolo 2](#2-attivare-il-debug-sulla-tv)); oppure collega il cavo USB e premi F5. |
| TV non autorizzata | Conferma sulla TV "Consentire il debug?" spuntando "Consenti sempre da questo computer". |
| connessione a … non riuscita | Controlla l'IP della TV e che il debug di rete sia attivo; TV e PC devono stare sulla stessa rete. Dopo un riavvio della TV il debug di rete a volte va riattivato. |
| adb non trovato | Config › ADB › Scarica / aggiorna da Google. |
| La VPN non risulta attiva | Se sulla TV hai premuto Annulla, premi Stop e poi Start. Se compare una richiesta di connessione VPN, confermala; se un'altra VPN è attiva, disattivala. |
| Monitor fermato dalla TV | Il monitoraggio sulla TV si è fermato (collegamento perso, debug spento, crash): premi Start. |
| L'icona VPN non compare | Config › Agent Android › Installa ora (concede il permesso overlay), poi Start. |
| App "Sistema TV (root)" | Alcune app della TV (per esempio RaiPlay o l'HbbTV sulle Philips) girano nel browser nativo della TV: Android non sa dire quale app sia, ma il dominio è corretto. |
| Posizione non rilevata da Windows | Attiva in Windows *Privacy e sicurezza › Posizione* (servizi di localizzazione e accesso per le app desktop), oppure scegli la posizione con il clic destro sulla mappa. |
| Database delle città assente | Config › Database città degli IP › Scarica / aggiorna. |
