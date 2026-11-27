# TVSnex — Benutzerhandbuch

TVSnex zeigt in Echtzeit, mit welchen Servern sich ein Android-Fernseher verbindet, während du ihn benutzt: welche App, welche Domain, welche IP, in welchem Land, mit wie viel Datenverkehr. Der Fernseher wird über adb mit dem PC verbunden, per WLAN oder USB. Auf dem Fernseher läuft eine kleine App (der *Agent*), die ein lokales VPN aufbaut und nur die Metadaten der Verbindungen liest: Inhalte werden nie entschlüsselt (kein MITM). Während der Überwachung bleibt auf dem Fernseher nur ein kleines VPN-Symbol unten links; alles andere siehst du am PC.

Die orangefarbenen Nummern in den Bildern entsprechen den nummerierten Listen im Text.

## Inhalt

1. [Bevor du beginnst](#1-bevor-du-beginnst)
2. [Debugging auf dem Fernseher einschalten](#2-debugging-auf-dem-fernseher-einschalten)
3. [Erster Start: Sprache und Nutzungsbedingungen](#3-erster-start-sprache-und-nutzungsbedingungen)
4. [Den Fernseher verbinden](#4-den-fernseher-verbinden)
5. [Weitere Einstellungen](#5-weitere-einstellungen)
6. [Das Hauptfenster](#6-das-hauptfenster)
7. [Überwachung starten und beenden](#7-überwachung-starten-und-beenden)
8. [Nicht vertraut und Vertraut](#8-nicht-vertraut-und-vertraut)
9. [Die Gefahrenskala](#9-die-gefahrenskala)
10. [Details und IP-Details](#10-details-und-ip-details)
11. [Karte](#11-karte)
12. [Graph](#12-graph)
13. [Zeitachse](#13-zeitachse)
14. [DNS](#14-dns)
15. [Alarme](#15-alarme)
16. [Fernsehbildschirm](#16-fernsehbildschirm)
17. [Sitzungen, Wiedergabe, Lesezeichen und Export](#17-sitzungen-wiedergabe-lesezeichen-und-export)
18. [Protokolle auf dem Fernseher](#18-protokolle-auf-dem-fernseher)
19. [Info und Lizenzen](#19-info-und-lizenzen)
20. [Häufige Probleme](#20-häufige-probleme)

---

## 1. Bevor du beginnst

Du brauchst:

- einen Windows-PC mit TVSnex im selben Heimnetz wie der Fernseher (WLAN oder Kabel);
- einen Android-Fernseher (Android TV, Google TV oder eine Android-Box, ab Android 5.0);
- auf dem Fernseher eingeschaltetes **Debugging** (siehe [Kapitel 2](#2-debugging-auf-dem-fernseher-einschalten)).

TVSnex installiert nichts im System. Es verwendet adb aus seinem Ordner `tools` (herunterladbar im Tab Einstellungen) oder das des Android SDK, falls es schon auf dem PC ist.

## 2. Debugging auf dem Fernseher einschalten

Das Debugging wird einmal mit der Fernbedienung eingeschaltet. Die Menünamen unterscheiden sich je nach Marke etwas; hier die häufigsten Wege.

**Entwickleroptionen freischalten**

1. Öffne die **Einstellungen** (das Zahnrad oben rechts auf dem Startbildschirm oder die Einstellungstaste der Fernbedienung).
2. Gehe zu **Geräteeinstellungen › Info** (bei Google TV: **System › Info**).
3. Scrolle zu **Build** (oder *Android TV OS-Build*) und drücke siebenmal hintereinander **OK**. Die Meldung *Du bist jetzt Entwickler* erscheint.
4. Gehe zurück: unter **Geräteeinstellungen** (oder **System**) gibt es jetzt **Entwickleroptionen**.

**Debugging einschalten**

Schalte in den **Entwickleroptionen** ein:

- **USB-Debugging** — immer nötig, bei vielen Fernsehern auch für die WLAN-Verbindung;
- **Netzwerk-Debugging** (oder **ADB-Debugging über Netzwerk**) — für die Verbindung per WLAN auf Port 5555;
- alternativ, bei Fernsehern mit Android 11 oder neuer, **Kabelloses Debugging**: der Fernseher zeigt eine IP-Adresse mit Port und unter *Gerät über Kopplungscode koppeln* einen zweiten Port und einen 6-stelligen Code.

**Die IP des Fernsehers finden**

**Einstellungen › Netzwerk und Internet** (oder **Netzwerk**): wähle das Netz des Fernsehers; die IP-Adresse steht auf der Detailseite (zum Beispiel `192.168.1.50`). Bei vielen Fernsehern steht sie auch unter **Geräteeinstellungen › Info › Status**.

**Fire TV (Amazon)**: **Einstellungen › Mein Fire TV › Info**, siebenmal auf den Gerätenamen drücken; dann **Entwickleroptionen › ADB-Debugging** einschalten.

Bei der ersten Verbindung fragt der Fernseher **„Debugging zulassen?“** (oder *USB-Debugging zulassen?*): setze den Haken bei **Von diesem Computer immer zulassen** und bestätige mit der Fernbedienung. Ohne Bestätigung sieht TVSnex den Fernseher als *nicht autorisiert*.

Wenn du TVSnex nicht mehr nutzt, kannst du das Debugging im selben Menü ausschalten: der Agent auf dem Fernseher stoppt dann von selbst.

## 3. Erster Start: Sprache und Nutzungsbedingungen

Beim ersten Start erscheint ein Fenster, das sich weder schließen noch hinter andere schieben lässt.

![Sprachauswahl](01-language.png)

1. **Wähle die Sprache**: Italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά oder Shqip. Sie gilt für das ganze Programm und für die App auf dem Fernseher (wird bei jedem Start übergeben); ändern kannst du sie später im Tab Einstellungen.

![Nutzungsbedingungen](02-terms.png)

1. **Lies die Nutzungsbedingungen** in der gewählten Sprache.
2. **Ich akzeptiere** wird erst aktiv, wenn du den Text bis zum Ende gescrollt hast. **Ich lehne ab** beendet das Programm.

Die Zustimmung wird gespeichert: das Fenster erscheint nur wieder, wenn sich die Version der Bedingungen ändert.

## 4. Den Fernseher verbinden

Die Verbindung wird im Tab **Einstellungen**, Bereich **Fernseher über WLAN · adb** hergestellt.

![Den Fernseher per WLAN verbinden](13-config-wifi.png)

1. **IP DES FERNSEHERS**: die Adresse aus [Kapitel 2](#2-debugging-auf-dem-fernseher-einschalten).
2. **PORT**: 5555 für *Netzwerk-Debugging*; bei *Kabellosem Debugging* der Port, den der Fernseher anzeigt.
3. **Verbinden** verbindet den Fernseher. Beim ersten Mal auf dem Fernseher *„Debugging zulassen?“* bestätigen. Der Fernseher erscheint oben im Menü **GERÄT**.
4. **Trennen** beendet die Verbindung (bei gestoppter Überwachung).
5. **Von USB zu WLAN**: ist der Fernseher per USB-Kabel verbunden, liest es seine IP, schaltet das Netzwerk-Debugging auf Port 5555 ein und verbindet sich per WLAN; danach kannst du das Kabel abziehen.
6. **Koppeln** (kabelloses Debugging ab Android 11): gib den **Port** und den **Code** ein, die der Fernseher unter *Gerät über Kopplungscode koppeln* zeigt, drücke Koppeln und dann **Verbinden** mit dem Port des kabellosen Debuggings (nicht dem Kopplungsport).
7. **Beim Programmstart verbinden**: verbindet den Fernseher bei jedem Start von TVSnex neu.

Die Verbindung geht auch per USB-Kabel, wenn der Fernseher einen dafür geeigneten USB-Anschluss hat: anstecken und **F5** drücken (oder ↻ neben dem Menü GERÄT).

## 5. Weitere Einstellungen

Jeder Download startet nur, wenn du seinen Knopf drückst, und lässt sich mit **Abbrechen** stoppen. Danach funktioniert alles ohne Netz.

- **ADB · Android Platform Tools** — **Von Google herunterladen / aktualisieren** legt adb in den Ordner `tools` des Programms. Fehlt es, verwendet TVSnex das des Android SDK.
- **Fernsehbildschirm · scrcpy** — **Von GitHub herunterladen / aktualisieren** lädt scrcpy für den Knopf [Fernsehbildschirm](#16-fernsehbildschirm).

![Standort, Datenbank und Karte](14-config-position.png)

1. **⌖ Von Windows (WLAN/GPS)**: der genaueste Standort. Er nutzt den Windows-Ortungsdienst dieses PCs, der im selben Haus steht wie der Fernseher (meist auf 100 m genau). In *Windows-Einstellungen › Datenschutz und Sicherheit › Standort* müssen die Ortungsdienste und der Zugriff für Desktop-Apps eingeschaltet sein. Beim ersten Start fragt TVSnex ihn selbst ab; der Knopf **⌖** der Karte tut dasselbe.
2. **BREITENGRAD, LÄNGENGRAD und NAME**: von Hand eingeben und **Standort speichern** drücken, oder Rechtsklick auf die Karte › **Meine Position hier setzen**. **Aus meiner öffentlichen IP ermitteln** ist nur ein Anhaltspunkt: es kann Dutzende Kilometer danebenliegen.
3. **IP-Städte-Datenbank**: **Herunterladen / aktualisieren** (DB-IP City Lite, ~60 MB) oder **.mmdb-Datei wählen…**. Sie wird gebraucht, um die Ziele auf der Karte zu zeichnen.
4. **Karte herunterladen**: die Karte auf Städteebene (Natural Earth 1:10m), einmal nach `pc/data` geladen und vom Programm gezeichnet, ohne Kacheln aus dem Internet. Ohne sie wird die mitgelieferte Grundkarte gezeigt.
5. **Dunkle Karte** ändert die Farben der Karte.

Weiter unten: **Organisationen der IPs** (DB-IP ASN Lite, für den Graph und die Spalte Org / ASN), **Reputationslisten** (Tracker, Malware, Tor), **IP-Details · Cloud-Bereiche** und die optionalen **API-Schlüssel** (VirusTotal, AbuseIPDB, Shodan, ipinfo.io), die nur auf dem PC gespeichert werden.

![Agent, Sprache und Aktualisierungen](15-config-agent.png)

1. **APK**: die App, die auf dem Fernseher installiert wird. Leer = die Standard-App (`TVSnex.apk` im Projektordner); **Durchsuchen…** für eine andere, dann **Speichern**.
2. **Jetzt installieren**: installiert die App sofort auf dem Fernseher und erteilt per adb die Berechtigungen (VPN vorab erlaubt, Overlay für das Symbol, Benachrichtigungen). Meist unnötig: Start erledigt das.
3. **Vom Fernseher deinstallieren**: entfernt die App nach einer Bestätigung. TVSnex deinstalliert sie nie von selbst.
4. **Sprache**: die Sprache des Programms und der App auf dem Fernseher.

**Aktualisierungen › Nach Updates suchen** prüft nur auf Knopfdruck, ob es eine neue Version gibt; es wird nichts heruntergeladen oder installiert.

## 6. Das Hauptfenster

![Hauptfenster](03-main.png)

1. **GERÄT**: der verbundene Fernseher (↻ oder **F5** aktualisieren die Liste). Rechts der Zustand der Überwachung und die Verbindungsart (WLAN oder USB).
2. **▶ Start monitor** startet die Überwachung; danach heißt der Knopf **■ Stop monitor**. Bei gestoppter Überwachung erscheint darunter **🗑 Alles leeren**, bei laufender **🔖 Lesezeichen**.
3. **📺 Fernsehbildschirm** zeigt den Bildschirm des Fernsehers am PC (siehe [Kapitel 16](#16-fernsehbildschirm)).
4. **Daten:** **Export CSV · JSON · pcapng**, **HTML-Bericht**, **Exportordner öffnen**.
5. **📖 Handbuch** öffnet dieses Handbuch. Das Suchfeld (**Strg+F**) markiert Treffer: **Enter** oder **F3** zum nächsten, **Umschalt+Enter** zum vorherigen.
6. **Optionen:** **DNS-Anfragen ausblenden**, **Reverse-DNS der IPs**, **Ansicht anhalten** (friert die Listen ein; die Daten kommen weiter an).
7. **Status:** die Lampen ADB, DEVICE, AGENT, VPN und STREAM, grün wenn der jeweilige Teil funktioniert.
8. **Zähler:** Verbindungen, Ziele, Nicht vertraut, Vertraut, Datenverkehr pro Sekunde.
9. **Tabs:** Einstellungen, Nicht vertraut, Vertraut, Karte, Graph, Zeitachse, DNS, Alarme, Sitzungen.
10. **Domain, IP oder App filtern** (**Strg+F**) und das Menü **SORTIEREN**.
11. **Details** der gewählten Zeile, mit dem Knopf **IP-Details**.
12. **Protokoll** mit den Meldungen des Programms.

## 7. Überwachung starten und beenden

1. Verbinde den Fernseher ([Kapitel 4](#4-den-fernseher-verbinden)): das Menü GERÄT zeigt sein Modell.
2. Drücke **▶ Start monitor**. TVSnex installiert die App auf dem Fernseher, falls sie fehlt oder eine andere Version hat, erteilt die Berechtigungen und startet sie.
3. Der Fernseher zeigt 5 Sekunden lang den **Hinweis**, dass die Netzwerküberwachung gleich beginnt, mit dem Knopf **Abbrechen**. Dann startet das lokale VPN, die App minimiert sich selbst und auf dem Fernseher bleibt nur das kleine **VPN-Symbol unten links** (dazu die Benachrichtigung).
4. Sind die Statuslampen grün, kommen die Verbindungen in den Listen an. Benutze den Fernseher wie gewohnt: Kanal wechseln, Apps öffnen.
5. Drücke **■ Stop monitor** zum Beenden: die Überwachung stoppt, das Symbol verschwindet und die App auf dem Fernseher wird geschlossen. **Die App bleibt installiert.** Die Sitzung wird im Tab Sitzungen gespeichert.

Die Überwachung stoppt auch von selbst, und die App wird geschlossen, wenn:

- die Verbindung zum PC länger als 30 Sekunden abbricht (WLAN weg, PC aus, Programm abgestürzt);
- das Debugging auf dem Fernseher ausgeschaltet wird;
- das VPN widerrufen oder durch ein anderes VPN ersetzt wird;
- die App abstürzt.

TVSnex **startet sie nie von selbst neu**: es schreibt das ins Protokoll (*Überwachung vom Fernseher beendet*) und wartet, bis du wieder Start drückst. Auch beim Schließen des Programms wird die Überwachung auf dem Fernseher beendet.

## 8. Nicht vertraut und Vertraut

Jedes Ziel (eine Domain, oder eine IP, wenn der Name unbekannt ist) steht in einer von zwei Listen: **Nicht vertraut** (jedes neue Ziel beginnt hier) und **Vertraut** (die du als vertrauenswürdig markiert hast).

![Nicht vertraute Ziele](04-untrusted.png)

1. **✓ TRUST** verschiebt das Ziel in die Liste Vertraut.
2. **Ziel**: die Domain (aus TLS, HTTP oder DNS) oder die IP. Die Farbe zeigt die Gefahrenstufe ([Kapitel 9](#9-die-gefahrenskala)).
3. **App**: die App des Fernsehers, die sich verbunden hat. *Fernsehersystem (root)* sind native Programme des Fernsehers (zum Beispiel der Browser oder HbbTV), *System-DNS-Resolver* sind die DNS-Anfragen von Android.
4. **Rep.**: Abzeichen *tracker*, *malware* oder *tor* aus den Reputationslisten.

Die weiteren Spalten: Aufgelöste IPs, Ports, Verb., Datenverkehr, Erste und Letzte, Org / ASN. Klick auf einen Spaltentitel sortiert.

![Vertraute Ziele](05-trusted.png)

1. **✕ UNTRUST** verschiebt das Ziel zurück zu den nicht vertrauten.
2. **✕ Allen misstrauen** verschiebt alle zurück, nach einer Bestätigung (nicht rückgängig zu machen).

Die Liste der vertrauten Ziele wird gespeichert und gilt auch für spätere Sitzungen.

## 9. Die Gefahrenskala

In der Liste Nicht vertraut hat jede Zeile eine Farbe. TVSnex vergibt Punkte für jedes Signal:

| Signal | Punkte |
|---|---|
| nur IP, kein Name | +1 |
| unbekannte Organisation (IP nicht in der ASN-Datenbank) | +1 |
| anderes Land als deines | +1 |
| verschlüsseltes DNS (DoH/DoT) | +1 |
| ungewöhnlicher Port (nicht 80, 443, 53…) | +2 |
| VPN-Anbieter (Anhaltspunkt) | +3 |
| gelisteter Tracker / Werbung | +4 |
| Tor-Exit-Knoten | +4 |
| gelistete Malware | +5 |

Allgemeine Signale ergeben höchstens 3 Punkte; Fuchsia und Violett gibt es nur über die Reputationslisten:

**0 weiß · 1 gelb · 2 orange · 3 rot · 4 fuchsia · 5 violett**

Im Bereich Details erklärt die Zeile *Gefahr*, welche Signale beigetragen haben.

## 10. Details und IP-Details

Wähle eine Zeile: der Bereich **Details** zeigt, ob das Ziel vertraut ist, die Verbindungen (und wie viele offen sind), Protokolle, Ports, die IPs mit der Quelle des Namens, die Gefahrenstufe und die letzten Verbindungen. **IP-Details** öffnet ein Fenster mit allem, was sich über die IP herausfinden lässt.

![IP-Details](06-ip-detail.png)

1. Die gesammelten Angaben: auf dieser IP gesehene Domains, PTR (Reverse-DNS), Cloud-Bereiche (AWS, Google, Azure, Cloudflare…), RDAP / WHOIS, TLS-Zertifikat (nur wenn *aktiver Kontakt* in den Einstellungen erlaubt ist) und die Dienste mit API-Schlüssel, falls eingerichtet.
2. **Details speichern** speichert das Ergebnis in einer Textdatei. **Aktualisieren** sammelt erneut.

PTR, Domains, Cloud-Listen und RDAP kontaktieren die IP nicht; das TLS-Zertifikat schon (der PC verbindet sich mit der IP).

## 11. Karte

![Karte](07-map.png)

Der Fernseher steht an deinem Standort; von dort führt eine Linie zur Stadt jedes Ziels: **grün** wenn vertraut, nach Gefahrenstufe gefärbt wenn nicht vertraut. Die Dicke wächst mit dem Datenverkehr; farbige Punkte sind ausgehender Verkehr, weiße eingehender.

1. **Legende**: Anzahlen, Gefahrenskala und Geschwindigkeit des Datenverkehrs.
2. **+ / −** Zoom (auch mit dem Mausrad; ziehen zum Verschieben, Doppelklick zum Heranzoomen).
3. **⌖** fragt Windows nach deinem aktuellen Standort und bringt die Karte dorthin. **⌂** zurück zu deinem Standort, **◯** die ganze Welt.
4. **◐** färbt die Länder nach ausgetauschtem Datenverkehr.
5. **Alle / Vertraut / Nicht vertraut**: welche Ziele gezeichnet werden.
6. **✦ Nur neue Verbindungen**: ab diesem Moment nur noch Verbindungen, die danach entstehen.
7. **Apps auf der Karte**: welche Apps gezeigt werden (**Alle zeigen**, **Alle ausblenden**).

Klick auf eine Linie oder einen Punkt: die Details des Ziels. Nahe Ziele werden in einer Kugel mit der Anzahl der IPs gruppiert. Rechtsklick › **Meine Position hier setzen**. **⧉** löst die Karte in ein eigenes Fenster.

## 12. Graph

![Graph](08-graph.png)

Der Graph zeigt, wer mit wem spricht: **Fernseher → App → Organisation (ASN) → Ziel**.

1. **Legende** und Hinweise: Klick hebt einen Knoten und seine Nachbarn hervor, Doppelklick auf eine App oder Organisation klappt den Zweig zu oder auf, Knoten lassen sich ziehen, Mausrad zoomt.
2. **Layout**: **Hierarchisch** (Standard), **Organisch**, **Kreisförmig**, **Raster**.

Auf den Verbindungslinien laufen Impulse des Datenverkehrs wie auf der Karte. Für die Organisationen braucht es die ASN-Datenbank (Einstellungen).

## 13. Zeitachse

![Zeitachse](09-timeline.png)

Bytes pro Sekunde jeder App im Zeitverlauf: über der Achse eingehender Verkehr (↓), darunter ausgehender (↑). Man sieht sofort, welche App streamt und welche im Hintergrund funkt. Wähle das Zeitfenster (**2, 5, 15 oder 30 min**); Klick auf einen Legendeneintrag blendet eine App aus oder ein; mit der Maus darüberfahren zeigt die Werte.

## 14. DNS

![DNS-Anfragen](10-dns.png)

1. **App**, die die Anfrage gestellt hat. Viele erscheinen als Anfragen des *System-DNS-Resolvers* von Android, nicht der App.
2. **Domain**, nach der gefragt wurde, mit Typ (A, AAAA, HTTPS…) und Antworten.
3. **Ergebnis** und Antwortzeit.

Ist auf dem Fernseher privates DNS (DoT) aktiv, sind die Anfragen nicht sichtbar: die Domain kommt trotzdem aus TLS (SNI). **Leeren** löscht die Liste.

## 15. Alarme

![Alarme](11-alerts.png)

1. **Typ**: neues nicht vertrautes Ziel, neues Land, ungewöhnlicher Port, Tracker/Malware, Tor/VPN, verschlüsseltes DNS.
2. **Detail** des Ereignisses (App, Ziel, IP und Port in den anderen Spalten).
3. **Leeren** löscht die Liste.

## 16. Fernsehbildschirm

**📺 Fernsehbildschirm** zeigt den Bildschirm des Fernsehers am PC und lässt ihn mit Maus und Tastatur steuern, über scrcpy (vorher in den Einstellungen herunterladen). Es funktioniert auch per WLAN. Die Knöpfe oben senden die Android-Tasten: Zurück, Home, letzte Apps, Ein/Aus, Lautstärke. Bei manchen Fernsehern erscheinen geschützte Inhalte von Streaming-Apps schwarz. Drücke den Knopf erneut (**Bildschirm schließen**), um es zu schließen.

## 17. Sitzungen, Wiedergabe, Lesezeichen und Export

Jede Überwachung, von Start bis Stopp, wird als **Sitzung** gespeichert.

![Sitzungen](12-sessions.png)

1. **Fernseher und Sitzungen**: die gespeicherten Sitzungen, nach Fernseher gruppiert, mit Beginn, Dauer, Verbindungen, nicht vertrauten, Alarmen und Wiedergabe. Wähle eine aus: rechts erscheinen die Details.
2. **Vergleichen**: zwei Sitzungen mit **Strg+Klick** wählen und Vergleichen drücken: gemeinsame, neue und verschwundene Ziele, neue Apps, neue Länder.
3. **▶ Wiedergabe** (bei gestoppter Überwachung): alle Ansichten spielen die Sitzung wie live ab. In der Leiste unten: Abspielen/Pause, Geschwindigkeit 1x/10x/60x, der Zeitregler mit den Lesezeichen und **■ Wiedergabe beenden**.
4. **Bericht** erstellt den HTML-Bericht der gewählten Sitzung und öffnet ihn im Browser (als PDF: *Drucken › Als PDF speichern*).

**🔖 Lesezeichen** (bei laufender Überwachung) markiert einen Moment mit einer Notiz, zum Beispiel „Netflix geöffnet“, und einem Bildschirmfoto des Fernsehers.

**Export CSV · JSON · pcapng** speichert die Verbindungen der Sitzung (pcapng öffnet sich in Wireshark, nur Metadaten). **🗑 Alles leeren** löscht bei gestoppter Überwachung die Daten der aktuellen Sitzung; gespeicherte Sitzungen und die Liste der vertrauten Ziele bleiben.

Karte, Graph, Details und Apps auf der Karte haben den Knopf **⧉**: der Bereich löst sich in ein eigenes Fenster (zum Beispiel auf einem zweiten Bildschirm). **⇲ Wieder andocken** setzt ihn zurück.

## 18. Protokolle auf dem Fernseher

Die App speichert auch auf dem Fernseher, in `/sdcard/Android/data/com.tvsnex.agent/files/logs/`:

- `connections-JJJJMMTT-hhmmss.csv` — eine Zeile pro Verbindung: Uhrzeit, App, App-Name, Protokoll, Domain, IP, Port, Quelle der Domain;
- `events-JJJJMMTT-hhmmss.jsonl` — alle Ereignisse, eines pro Zeile.

Herunterladen auf den PC über die Befehlszeile: `python pc/tvsnex.py pull` (nach `pc/logs/`). Die Dateien rotieren bei 20 MB, auf dem Fernseher bleiben höchstens 300 MB; beim Deinstallieren der App werden sie gelöscht.

## 19. Info und Lizenzen

Klick auf **Info und Lizenzen** in der unteren Leiste: Version, Autor, Lizenz (GPL-3.0), Daten und Komponenten Dritter mit ihren Lizenzen und die **Nutzungsbedingungen**.

![Info und Lizenzen](16-about.png)

## 20. Häufige Probleme

| Meldung | Was tun |
|---|---|
| Kein Fernseher verbunden | Einstellungen › Fernseher über WLAN › Verbinden, mit eingeschaltetem Debugging ([Kapitel 2](#2-debugging-auf-dem-fernseher-einschalten)); oder das USB-Kabel anstecken und F5 drücken. |
| Fernseher nicht autorisiert | Auf dem Fernseher „Debugging zulassen?“ bestätigen und „Von diesem Computer immer zulassen“ anhaken. |
| Verbindung zu … fehlgeschlagen | IP des Fernsehers prüfen und ob das Netzwerk-Debugging an ist; Fernseher und PC müssen im selben Netz sein. Nach einem Neustart des Fernsehers muss das Netzwerk-Debugging manchmal neu eingeschaltet werden. |
| adb nicht gefunden | Einstellungen › ADB › Von Google herunterladen / aktualisieren. |
| Das VPN ist nicht aktiv | Wenn du auf dem Fernseher Abbrechen gedrückt hast: Stopp und dann Start. Erscheint eine VPN-Verbindungsanfrage, bestätige sie; ist ein anderes VPN aktiv, schalte es aus. |
| Überwachung vom Fernseher beendet | Die Überwachung auf dem Fernseher hat gestoppt (Verbindung weg, Debugging aus, Absturz): Start drücken. |
| Das VPN-Symbol erscheint nicht | Einstellungen › Android-Agent › Jetzt installieren (erteilt die Overlay-Berechtigung), dann Start. |
| App „Fernsehersystem (root)“ | Manche Apps des Fernsehers (zum Beispiel RaiPlay oder HbbTV bei Philips) laufen im nativen Browser des Fernsehers: Android kann die App nicht benennen, die Domain stimmt aber. |
| Standort von Windows nicht ermittelt | In Windows *Datenschutz und Sicherheit › Standort* einschalten (Ortungsdienste und Zugriff für Desktop-Apps) oder den Standort per Rechtsklick auf der Karte wählen. |
| Städte-Datenbank fehlt | Einstellungen › IP-Städte-Datenbank › Herunterladen / aktualisieren. |
