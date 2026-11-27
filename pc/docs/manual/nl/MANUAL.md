# TVSnex — Gebruikershandleiding

TVSnex toont in realtime met welke servers een Android-tv verbinding maakt terwijl je hem gebruikt: welke app, welk domein, welk IP, in welk land, met hoeveel verkeer. De tv wordt met adb aan de pc gekoppeld, via wifi of USB. Op de tv draait een kleine app (de *agent*) die een lokale VPN opzet en alleen de metadata van de verbindingen leest: de inhoud van het verkeer wordt nooit ontsleuteld (geen MITM). Tijdens de monitoring blijft op de tv alleen een klein VPN-pictogram linksonder zichtbaar; al het andere bekijk je op de pc.

De oranje nummers op de afbeeldingen komen overeen met de genummerde lijsten in de tekst.

## Inhoud

1. [Voordat je begint](#1-voordat-je-begint)
2. [Foutopsporing op de tv aanzetten](#2-foutopsporing-op-de-tv-aanzetten)
3. [Eerste start: taal en gebruiksvoorwaarden](#3-eerste-start-taal-en-gebruiksvoorwaarden)
4. [De tv verbinden](#4-de-tv-verbinden)
5. [Overige instellingen](#5-overige-instellingen)
6. [Het hoofdvenster](#6-het-hoofdvenster)
7. [De monitoring starten en stoppen](#7-de-monitoring-starten-en-stoppen)
8. [Niet vertrouwd en Vertrouwd](#8-niet-vertrouwd-en-vertrouwd)
9. [De gevarenschaal](#9-de-gevarenschaal)
10. [Details en IP-detail](#10-details-en-ip-detail)
11. [Kaart](#11-kaart)
12. [Graaf](#12-graaf)
13. [Tijdlijn](#13-tijdlijn)
14. [DNS](#14-dns)
15. [Meldingen](#15-meldingen)
16. [Tv-scherm](#16-tv-scherm)
17. [Sessies, replay, bladwijzers en export](#17-sessies-replay-bladwijzers-en-export)
18. [Logboeken op de tv](#18-logboeken-op-de-tv)
19. [Info en licenties](#19-info-en-licenties)
20. [Veelvoorkomende problemen](#20-veelvoorkomende-problemen)

---

## 1. Voordat je begint

Je hebt nodig:

- een Windows-pc met TVSnex, op hetzelfde thuisnetwerk als de tv (wifi of kabel);
- een Android-tv (Android TV, Google TV of een Android-box, Android 5.0 of nieuwer);
- **foutopsporing** aan op de tv (zie [hoofdstuk 2](#2-foutopsporing-op-de-tv-aanzetten)).

TVSnex installeert niets in het systeem. Het gebruikt adb uit zijn eigen map `tools` (te downloaden in het tabblad Instellingen) of die van de Android SDK, als die al op de pc staat.

## 2. Foutopsporing op de tv aanzetten

Foutopsporing zet je één keer aan, met de afstandsbediening. De menunamen verschillen wat per merk; hieronder de meest gebruikte wegen.

**Ontwikkelaarsopties ontgrendelen**

1. Open **Instellingen** (het tandwiel rechtsboven op het startscherm, of de instellingentoets van de afstandsbediening).
2. Ga naar **Apparaatvoorkeuren › Over** (op Google TV: **Systeem › Over**).
3. Ga naar **Build** (of *Android TV OS-build*) en druk zeven keer achter elkaar op **OK**. De melding *Je bent nu ontwikkelaar* verschijnt.
4. Ga terug: onder **Apparaatvoorkeuren** (of **Systeem**) staat nu **Ontwikkelaarsopties**.

**Foutopsporing aanzetten**

Zet in **Ontwikkelaarsopties** aan:

- **USB-foutopsporing** — altijd nodig, op veel tv's ook voor de verbinding via wifi;
- **Netwerkfoutopsporing** (of **ADB-foutopsporing via netwerk**) — om via wifi te verbinden op poort 5555;
- of, op tv's met Android 11 of nieuwer, **Draadloze foutopsporing**: de tv toont een IP-adres met een poort en, via *Apparaat koppelen met koppelingscode*, een tweede poort en een code van 6 cijfers.

**Het IP van de tv vinden**

**Instellingen › Netwerk en internet** (of **Netwerk**): kies het netwerk van de tv; het IP-adres staat op de detailpagina (bijvoorbeeld `192.168.1.50`). Op veel tv's staat het ook onder **Apparaatvoorkeuren › Over › Status**.

**Fire TV (Amazon)**: **Instellingen › Mijn Fire TV › Over**, druk zeven keer op de apparaatnaam; zet dan **Ontwikkelaarsopties › ADB-foutopsporing** aan.

Bij de eerste verbinding vraagt de tv **"Foutopsporing toestaan?"** (of *USB-foutopsporing toestaan?*): vink **Altijd toestaan vanaf deze computer** aan en bevestig met de afstandsbediening. Zonder bevestiging ziet TVSnex de tv als *niet geautoriseerd*.

Gebruik je TVSnex niet meer, dan kun je foutopsporing in hetzelfde menu uitzetten: de agent op de tv stopt dan vanzelf.

## 3. Eerste start: taal en gebruiksvoorwaarden

Bij de eerste start verschijnt een venster dat je niet kunt sluiten of achter andere vensters kunt zetten.

![Taalkeuze](01-language.png)

1. **Kies de taal**: Italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά of Shqip. Ze geldt voor het hele programma en voor de app op de tv (wordt bij elke Start meegegeven); je wijzigt ze later in het tabblad Instellingen.

![Gebruiksvoorwaarden](02-terms.png)

1. **Lees de gebruiksvoorwaarden** in de gekozen taal.
2. **Ik accepteer** wordt pas actief als je de tekst tot het einde hebt gescrold. **Ik weiger** sluit het programma.

De acceptatie wordt bewaard: het venster komt alleen terug als de versie van de voorwaarden verandert.

## 4. De tv verbinden

De verbinding maak je in het tabblad **Instellingen**, kader **Tv via wifi · adb**.

![De tv via wifi verbinden](13-config-wifi.png)

1. **IP VAN DE TV**: het adres uit [hoofdstuk 2](#2-foutopsporing-op-de-tv-aanzetten).
2. **POORT**: 5555 voor *Netwerkfoutopsporing*; bij *Draadloze foutopsporing* de poort die de tv toont.
3. **Verbinden** verbindt de tv. Bevestig de eerste keer *"Foutopsporing toestaan?"* op de tv. De tv verschijnt in het menu **APPARAAT** bovenaan.
4. **Verbreken** sluit de verbinding (met gestopte monitoring).
5. **Van USB naar wifi**: is de tv met een USB-kabel verbonden, dan leest het haar IP, zet netwerkfoutopsporing aan op poort 5555 en verbindt via wifi; daarna kun je de kabel losmaken.
6. **Koppelen** (draadloze foutopsporing van Android 11+): vul de **poort** en de **code** in die de tv toont bij *Apparaat koppelen met koppelingscode*, druk op Koppelen en daarna op **Verbinden** met de poort van draadloze foutopsporing (niet die van het koppelen).
7. **Verbinden bij het starten van het programma**: verbindt de tv opnieuw telkens als je TVSnex opent.

Verbinden kan ook met een USB-kabel, als de tv een USB-poort heeft die geschikt is voor foutopsporing: sluit hem aan en druk op **F5** (of ↻ naast het menu APPARAAT).

## 5. Overige instellingen

Elke download gebeurt alleen als je op de knop drukt en is te stoppen met **Afbreken**. Daarna werkt alles zonder netwerk.

- **ADB · Android Platform Tools** — **Downloaden / bijwerken van Google** zet adb in de map `tools` van het programma. Ontbreekt het, dan gebruikt TVSnex dat van de Android SDK.
- **Tv-scherm · scrcpy** — **Downloaden / bijwerken van GitHub** downloadt scrcpy, voor de knop [Tv-scherm](#16-tv-scherm).

![Locatie, database en kaart](14-config-position.png)

1. **⌖ Van Windows (wifi/gps)**: de nauwkeurigste locatie. Ze gebruikt de Windows-locatiedienst van deze pc, die in hetzelfde huis staat als de tv (meestal binnen 100 m). In *Windows-instellingen › Privacy en beveiliging › Locatie* moeten de locatievoorzieningen en de toegang voor bureaublad-apps aan staan. Bij de eerste start vraagt TVSnex haar zelf op; de knop **⌖** van de kaart doet hetzelfde.
2. **BREEDTEGRAAD, LENGTEGRAAD en NAAM**: vul ze handmatig in en druk op **Locatie opslaan**, of rechtsklik op de kaart › **Mijn positie hier instellen**. **Detecteren via mijn publieke IP** is slechts indicatief: het kan tientallen kilometers afwijken.
3. **IP-stedendatabase**: **Downloaden / bijwerken** (DB-IP City Lite, ~60 MB) of **.mmdb-bestand kiezen…**. Nodig om de bestemmingen op de kaart te tekenen.
4. **Kaart downloaden**: de kaart op stadsniveau (Natural Earth 1:10m), één keer gedownload in `pc/data` en door het programma getekend, zonder tegels van internet. Zonder deze kaart zie je de meegeleverde basiskaart.
5. **Donkere kaart** wijzigt de kleuren van de kaart.

Verder naar beneden: **Organisaties van de IP's** (DB-IP ASN Lite, voor de Graaf en de kolom Org / ASN), **Reputatielijsten** (trackers, malware, Tor), **IP-detail · cloudbereiken** en de optionele **API-sleutels** (VirusTotal, AbuseIPDB, Shodan, ipinfo.io), alleen op de pc opgeslagen.

![Agent, taal en updates](15-config-agent.png)

1. **APK**: de app die op de tv wordt geïnstalleerd. Leeg = de standaard-app (`TVSnex.apk` in de projectmap); **Bladeren…** om een andere te kiezen, dan **Opslaan**.
2. **Nu installeren**: installeert de app meteen op de tv en verleent via adb de rechten (VPN vooraf toegestaan, overlay voor het pictogram, meldingen). Meestal niet nodig: Start doet het.
3. **Van de tv verwijderen**: verwijdert de app van de tv, na een bevestiging. TVSnex verwijdert haar nooit vanzelf.
4. **Taal**: de taal van het programma en van de app op de tv.

**Updates › Controleren op updates** controleert, alleen als je erop drukt, of er een nieuwe versie is; er wordt niets gedownload of geïnstalleerd.

## 6. Het hoofdvenster

![Hoofdvenster](03-main.png)

1. **APPARAAT**: de verbonden tv (↻ of **F5** vernieuwen de lijst). Rechts de toestand van de monitoring en het soort verbinding (wifi of USB).
2. **▶ Start monitor** start de monitoring; daarna wordt de knop **■ Stop monitor**. Bij gestopte monitoring verschijnt eronder **🗑 Alles wissen**; tijdens de monitoring **🔖 Bladwijzer**.
3. **📺 Tv-scherm** toont het scherm van de tv op de pc (zie [hoofdstuk 16](#16-tv-scherm)).
4. **Gegevens:** **Exporteer CSV · JSON · pcapng**, **HTML-rapport**, **Exportmap openen**.
5. **📖 Handleiding** opent deze handleiding. Het zoekvak (**Ctrl+F**) markeert de treffers: **Enter** of **F3** de volgende, **Shift+Enter** de vorige.
6. **Opties:** **DNS-query's verbergen**, **Reverse DNS van IP's**, **Weergave pauzeren** (bevriest de lijsten; de gegevens blijven binnenkomen).
7. **Status:** de lampjes ADB, DEVICE, AGENT, VPN en STREAM, groen als dat onderdeel werkt.
8. **Tellers:** Verbindingen, Bestemmingen, Niet vertrouwd, Vertrouwd, Verkeer per seconde.
9. **Tabbladen:** Instellingen, Niet vertrouwd, Vertrouwd, Kaart, Graaf, Tijdlijn, DNS, Meldingen, Sessies.
10. **Filter domein, IP of app** (**Ctrl+F**) en het menu **SORTEREN**.
11. **Details** van de gekozen rij, met de knop **IP-detail**.
12. **Logboek** met de berichten van het programma.

## 7. De monitoring starten en stoppen

1. Verbind de tv ([hoofdstuk 4](#4-de-tv-verbinden)): het menu APPARAAT toont haar model.
2. Druk op **▶ Start monitor**. TVSnex installeert de app op de tv als ze ontbreekt of een andere versie is, verleent de rechten en start haar.
3. De tv toont 5 seconden de **melding** dat de netwerkmonitoring gaat beginnen, met een knop **Annuleren**. Daarna start de lokale VPN, minimaliseert de app zichzelf en blijft op de tv alleen het kleine **VPN-pictogram linksonder** (plus de melding in de balk).
4. Als de statuslampjes groen zijn, komen de verbindingen in de lijsten. Gebruik de tv zoals altijd: zap, open apps.
5. Druk op **■ Stop monitor** om te stoppen: de monitoring stopt, het pictogram verdwijnt en de app op de tv sluit. **De app blijft geïnstalleerd.** De sessie wordt bewaard in het tabblad Sessies.

De monitoring stopt ook vanzelf, en de app sluit, als:

- de verbinding met de pc langer dan 30 seconden wegvalt (wifi weg, pc uit, programma abrupt gesloten);
- foutopsporing op de tv wordt uitgezet;
- de VPN wordt ingetrokken of door een andere VPN vervangen;
- de app crasht.

TVSnex **start haar nooit vanzelf opnieuw**: het schrijft het in het logboek (*Monitor gestopt door de tv*) en wacht tot je weer op Start drukt. Ook het sluiten van het programma stopt de monitoring op de tv.

## 8. Niet vertrouwd en Vertrouwd

Elke bestemming (een domein, of een IP als de naam onbekend is) staat in een van twee lijsten: **Niet vertrouwd** (elke nieuwe bestemming begint hier) en **Vertrouwd** (die je als vertrouwd hebt gemarkeerd).

![Niet vertrouwde bestemmingen](04-untrusted.png)

1. **✓ TRUST** zet de bestemming in de lijst Vertrouwd.
2. **Bestemming**: het domein (uit TLS, HTTP of DNS) of het IP. De kleur geeft het gevaar aan ([hoofdstuk 9](#9-de-gevarenschaal)).
3. **App**: de app van de tv die verbinding maakte. *Tv-systeem (root)* zijn eigen programma's van de tv (bijvoorbeeld de browser of HbbTV), *DNS-resolver van het systeem* zijn de DNS-query's van Android.
4. **Rep.**: badges *tracker*, *malware* of *tor* uit de reputatielijsten.

De andere kolommen: Opgeloste IP's, Poorten, Conn, Verkeer, Eerste en Laatste, Org / ASN. Klik op een kolomtitel om te sorteren.

![Vertrouwde bestemmingen](05-trusted.png)

1. **✕ UNTRUST** zet de bestemming terug bij de niet vertrouwde.
2. **✕ Alles wantrouwen** zet ze allemaal terug, na een bevestiging (niet ongedaan te maken).

De lijst met vertrouwde bestemmingen wordt bewaard en geldt ook voor latere sessies.

## 9. De gevarenschaal

In de lijst Niet vertrouwd heeft elke rij een kleur. TVSnex telt punten op voor elk signaal:

| Signaal | Punten |
|---|---|
| alleen IP, geen naam | +1 |
| onbekende organisatie (IP niet in de ASN-database) | +1 |
| ander land dan het jouwe | +1 |
| versleutelde DNS (DoH/DoT) | +1 |
| ongebruikelijke poort (niet 80, 443, 53…) | +2 |
| VPN-aanbieder (indicatief) | +3 |
| tracker / reclame op de lijst | +4 |
| Tor-exitnode | +4 |
| malware op de lijst | +5 |

Algemene signalen geven hoogstens 3 punten; fuchsia en paars haal je alleen met de reputatielijsten:

**0 wit · 1 geel · 2 oranje · 3 rood · 4 fuchsia · 5 paars**

In het kader Details legt de regel *risico* uit welke signalen hebben bijgedragen.

## 10. Details en IP-detail

Kies een rij: het kader **Details** toont of de bestemming vertrouwd is, de verbindingen (en hoeveel er open zijn), protocollen, poorten, de IP's met de bron van de naam, het gevaar en de laatste verbindingen. **IP-detail** opent een venster met alles wat over het IP te weten valt.

![IP-detail](06-ip-detail.png)

1. De verzamelde gegevens: domeinen gezien op dit IP, PTR (reverse DNS), cloudbereiken (AWS, Google, Azure, Cloudflare…), RDAP / WHOIS, TLS-certificaat (alleen als *actief contact* in Instellingen is toegestaan) en de diensten met API-sleutel, als die zijn ingesteld.
2. **Detail opslaan** bewaart het resultaat in een tekstbestand. **Vernieuwen** verzamelt opnieuw.

PTR, domeinen, cloudlijsten en RDAP maken geen contact met het IP; het TLS-certificaat wel (de pc maakt verbinding met het IP).

## 11. Kaart

![Kaart](07-map.png)

De tv staat op jouw locatie; van daaruit loopt een lijn naar de stad van elke bestemming: **groen** als vertrouwd, gekleurd naar gevaar als niet vertrouwd. De dikte groeit met het verkeer; gekleurde stipjes zijn uitgaand verkeer, witte inkomend.

1. **Legenda**: aantallen, gevarenschaal en snelheid van het verkeer.
2. **+ / −** zoomen (ook met het wieltje; slepen om te verplaatsen, dubbelklikken om in te zoomen).
3. **⌖** vraagt Windows om je huidige locatie en brengt de kaart daarheen. **⌂** terug naar je locatie, **◯** de hele wereld.
4. **◐** kleurt de landen naar uitgewisseld verkeer.
5. **Alle / Vertrouwd / Niet vertrouwd**: welke bestemmingen getekend worden.
6. **✦ Alleen nieuwe verbindingen**: vanaf dat moment alleen verbindingen die daarna ontstaan.
7. **Apps op de kaart**: welke apps te tonen (**Alles tonen**, **Alles verbergen**).

Klik op een lijn of punt: de details van de bestemming. Nabije bestemmingen worden gegroepeerd in een bol met het aantal IP's. Rechtsklik › **Mijn positie hier instellen**. **⧉** maakt de kaart los in een apart venster.

## 12. Graaf

![Graaf](08-graph.png)

De graaf toont wie met wie praat: **tv → app → organisatie (ASN) → bestemming**.

1. **Legenda** en tips: klik om een knoop en zijn buren te markeren, dubbelklik op een app of organisatie om de tak in of uit te klappen, sleep de knopen, wieltje om te zoomen.
2. **Indeling**: **Hiërarchisch** (standaard), **Organisch**, **Cirkelvormig**, **Raster**.

Over de verbindingen lopen verkeersimpulsen zoals op de kaart. Voor de organisaties is de ASN-database nodig (Instellingen).

## 13. Tijdlijn

![Tijdlijn](09-timeline.png)

Bytes per seconde van elke app in de tijd: boven de as inkomend verkeer (↓), eronder uitgaand (↑). Je ziet meteen welke app streamt en welke op de achtergrond communiceert. Kies het venster (**2, 5, 15 of 30 min**); klik op een legenda-item om een app te verbergen of te tonen; beweeg de muis erover om de waarden te lezen.

## 14. DNS

![DNS-query's](10-dns.png)

1. **App** die de query deed. Veel lijken gedaan door de *DNS-resolver van het systeem* van Android, niet door de app.
2. **Domein** dat werd opgevraagd, met type (A, AAAA, HTTPS…) en antwoorden.
3. **Resultaat** en antwoordtijd.

Met privé-DNS (DoT) aan op de tv zijn de query's niet zichtbaar: het domein komt toch uit TLS (SNI). **Leegmaken** wist de lijst.

## 15. Meldingen

![Meldingen](11-alerts.png)

1. **Type**: nieuwe niet vertrouwde bestemming, nieuw land, ongebruikelijke poort, tracker/malware, Tor/VPN, versleutelde DNS.
2. **Detail** van de gebeurtenis (App, Bestemming, IP en Poort in de andere kolommen).
3. **Leegmaken** wist de lijst.

## 16. Tv-scherm

**📺 Tv-scherm** toont het scherm van de tv op de pc en laat je hem met muis en toetsenbord bedienen, via scrcpy (download het eerst in Instellingen). Werkt ook via wifi. De knoppen bovenaan sturen de Android-toetsen: terug, start, recente apps, aan/uit, volume. Op sommige tv's verschijnt beschermde inhoud van streaming-apps zwart. Druk nogmaals op de knop (**Scherm sluiten**) om het te sluiten.

## 17. Sessies, replay, bladwijzers en export

Elke monitoring, van Start tot Stop, wordt bewaard als **sessie**.

![Sessies](12-sessions.png)

1. **Tv en sessies**: de bewaarde sessies, gegroepeerd per tv, met begin, duur, verbindingen, niet vertrouwd, meldingen en replay. Kies er een: rechts verschijnt het detail.
2. **Vergelijken**: kies twee sessies met **Ctrl+klik** en druk op Vergelijken: gemeenschappelijke, nieuwe en verdwenen bestemmingen, nieuwe apps, nieuwe landen.
3. **▶ Opnieuw bekijken** (met gestopte monitoring): alle weergaven spelen de sessie af alsof ze live is. In de balk onderaan: afspelen/pauze, snelheid 1x/10x/60x, de tijdschuif met de bladwijzers en **■ Replay sluiten**.
4. **Rapport** maakt het HTML-rapport van de gekozen sessie en opent het in de browser (voor een pdf: *Afdrukken › Opslaan als pdf*).

**🔖 Bladwijzer** (tijdens de monitoring) markeert een moment met een notitie, bijvoorbeeld "Netflix geopend", en een schermafbeelding van de tv.

**Exporteer CSV · JSON · pcapng** bewaart de verbindingen van de sessie (pcapng opent in Wireshark, alleen metadata). **🗑 Alles wissen** wist, met gestopte monitoring, de gegevens van de huidige sessie; bewaarde sessies en de lijst met vertrouwde blijven.

Kaart, Graaf, Details en Apps op de kaart hebben de knop **⧉**: het paneel komt los in een apart venster (bijvoorbeeld op een tweede scherm). **⇲ Weer vastzetten** zet het terug.

## 18. Logboeken op de tv

De app bewaart ook op de tv, in `/sdcard/Android/data/com.tvsnex.agent/files/logs/`:

- `connections-JJJJMMDD-hhmmss.csv` — één rij per verbinding: tijd, app, naam van de app, protocol, domein, IP, poort, bron van het domein;
- `events-JJJJMMDD-hhmmss.jsonl` — alle gebeurtenissen, één per regel.

Download ze naar de pc via de opdrachtregel: `python pc/tvsnex.py pull` (naar `pc/logs/`). De bestanden roteren bij 20 MB en op de tv blijft hoogstens 300 MB; bij het verwijderen van de app worden ze gewist.

## 19. Info en licenties

Klik op **Info en licenties** in de onderste balk: versie, auteur, licentie (GPL-3.0), gegevens en onderdelen van derden met hun licenties, en de **Gebruiksvoorwaarden**.

![Info en licenties](16-about.png)

## 20. Veelvoorkomende problemen

| Melding | Wat te doen |
|---|---|
| Geen tv verbonden | Instellingen › Tv via wifi › Verbinden, met foutopsporing aan op de tv ([hoofdstuk 2](#2-foutopsporing-op-de-tv-aanzetten)); of sluit de USB-kabel aan en druk op F5. |
| Tv niet geautoriseerd | Bevestig "Foutopsporing toestaan?" op de tv en vink "Altijd toestaan vanaf deze computer" aan. |
| verbinding met … mislukt | Controleer het IP van de tv en of netwerkfoutopsporing aan staat; tv en pc moeten op hetzelfde netwerk zitten. Na een herstart van de tv moet netwerkfoutopsporing soms opnieuw aan. |
| adb niet gevonden | Instellingen › ADB › Downloaden / bijwerken van Google. |
| De VPN is niet actief | Heb je op de tv Annuleren gekozen, druk dan op Stop en daarna op Start. Verschijnt een VPN-verbindingsverzoek, bevestig het; staat er een andere VPN aan, zet die uit. |
| Monitor gestopt door de tv | De monitoring op de tv is gestopt (verbinding weg, foutopsporing uit, crash): druk op Start. |
| Het VPN-pictogram verschijnt niet | Instellingen › Android-agent › Nu installeren (verleent de overlay-toestemming), dan Start. |
| App "Tv-systeem (root)" | Sommige apps van de tv (bijvoorbeeld RaiPlay of HbbTV op Philips) draaien in de eigen browser van de tv: Android kan niet zeggen welke app het is, maar het domein klopt. |
| Locatie niet gevonden door Windows | Zet in Windows *Privacy en beveiliging › Locatie* aan (locatievoorzieningen en toegang voor bureaublad-apps), of kies de locatie met rechtsklik op de kaart. |
| Stedendatabase ontbreekt | Instellingen › IP-stedendatabase › Downloaden / bijwerken. |
