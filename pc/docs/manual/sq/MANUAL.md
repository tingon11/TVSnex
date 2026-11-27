# TVSnex — Manuali i përdorimit

TVSnex tregon në kohë reale me cilët serverë lidhet një televizor Android ndërsa e përdor: cili aplikacion, cili domen, cila IP, në cilin vend, me sa trafik. Televizori lidhet me PC-në me adb, me Wi-Fi ose me USB. Në televizor punon një aplikacion i vogël (*agjenti*) që krijon një VPN lokale dhe lexon vetëm metadatat e lidhjeve: përmbajtja e trafikut nuk deshifrohet kurrë (pa MITM). Gjatë monitorimit në televizor mbetet e dukshme vetëm një ikonë e vogël VPN poshtë majtas; të gjitha të tjerat i shikon në PC.

Numrat portokalli në figura përputhen me listat e numëruara të tekstit.

## Përmbajtja

1. [Para se të fillosh](#1-para-se-të-fillosh)
2. [Aktivizimi i korrigjimit në televizor](#2-aktivizimi-i-korrigjimit-në-televizor)
3. [Nisja e parë: gjuha dhe kushtet e përdorimit](#3-nisja-e-parë-gjuha-dhe-kushtet-e-përdorimit)
4. [Lidhja e televizorit](#4-lidhja-e-televizorit)
5. [Cilësimet e tjera](#5-cilësimet-e-tjera)
6. [Dritarja kryesore](#6-dritarja-kryesore)
7. [Nisja dhe ndalimi i monitorimit](#7-nisja-dhe-ndalimi-i-monitorimit)
8. [Jo të besuara dhe Të besuara](#8-jo-të-besuara-dhe-të-besuara)
9. [Shkalla e rrezikshmërisë](#9-shkalla-e-rrezikshmërisë)
10. [Detajet dhe Detaje IP](#10-detajet-dhe-detaje-ip)
11. [Harta](#11-harta)
12. [Grafi](#12-grafi)
13. [Kronologjia](#13-kronologjia)
14. [DNS](#14-dns)
15. [Sinjalizimet](#15-sinjalizimet)
16. [Ekrani i televizorit](#16-ekrani-i-televizorit)
17. [Sesionet, riprodhimi, shënimet dhe eksporti](#17-sesionet-riprodhimi-shënimet-dhe-eksporti)
18. [Regjistrat e ruajtur në televizor](#18-regjistrat-e-ruajtur-në-televizor)
19. [Info dhe licenca](#19-info-dhe-licenca)
20. [Probleme të shpeshta](#20-probleme-të-shpeshta)

---

## 1. Para se të fillosh

Të duhen:

- një PC Windows me TVSnex, në të njëjtin rrjet të shtëpisë me televizorin (Wi-Fi ose kabllo);
- një televizor Android (Android TV, Google TV ose një kuti Android, Android 5.0 ose më i ri);
- **korrigjimi** i aktivizuar në televizor (shih [kapitullin 2](#2-aktivizimi-i-korrigjimit-në-televizor)).

TVSnex nuk instalon asgjë në sistem. Përdor adb nga dosja e vet `tools` (e shkarkueshme nga skeda Cilësimet) ose atë të Android SDK, nëse është tashmë në PC.

## 2. Aktivizimi i korrigjimit në televizor

Korrigjimi aktivizohet një herë, me telekomandë. Emrat e menyve ndryshojnë pak sipas markës; më poshtë janë rrugët më të zakonshme.

**Zhbllokimi i opsioneve të zhvilluesit**

1. Hap **Cilësimet** (ingranazhi lart djathtas në ekranin kryesor ose butoni i cilësimeve në telekomandë).
2. Shko te **Preferencat e pajisjes › Rreth** (në Google TV: **Sistemi › Rreth**).
3. Zbrit te **Build** (ose *Build i Android TV OS*) dhe shtyp **OK** shtatë herë rresht. Shfaqet mesazhi *Tani je zhvillues*.
4. Kthehu mbrapa: te **Preferencat e pajisjes** (ose **Sistemi**) tani ka **Opsionet e zhvilluesit**.

**Aktivizimi i korrigjimit**

Te **Opsionet e zhvilluesit** aktivizo:

- **Korrigjimi USB** — gjithmonë i nevojshëm, në shumë televizorë edhe për lidhjen me Wi-Fi;
- **Korrigjimi i rrjetit** (ose **Korrigjimi ADB përmes rrjetit**) — për t'u lidhur me Wi-Fi në portën 5555;
- ose, në televizorët me Android 11 e më të rinj, **Korrigjimi pa tel**: televizori shfaq një adresë IP me portë dhe, me *Çifto pajisjen me kod çiftimi*, një portë të dytë dhe një kod me 6 shifra.

**Gjetja e IP-së së televizorit**

**Cilësimet › Rrjeti dhe interneti** (ose **Rrjeti**): zgjidh rrjetin e televizorit; adresa IP është në faqen e detajeve (për shembull `192.168.1.50`). Në shumë televizorë është edhe te **Preferencat e pajisjes › Rreth › Gjendja**.

**Fire TV (Amazon)**: **Cilësimet › My Fire TV › Rreth**, shtyp shtatë herë mbi emrin e pajisjes; pastaj aktivizo **Opsionet e zhvilluesit › Korrigjimi ADB**.

Në lidhjen e parë televizori pyet **«Të lejohet korrigjimi?»** (ose *Të lejohet korrigjimi USB?*): shëno **Lejo gjithmonë nga ky kompjuter** dhe konfirmo me telekomandë. Pa konfirmim, TVSnex e sheh televizorin si *të paautorizuar*.

Kur nuk e përdor më TVSnex, mund ta çaktivizosh korrigjimin në të njëjtën meny: agjenti në televizor ndalet vetë.

## 3. Nisja e parë: gjuha dhe kushtet e përdorimit

Në hapjen e parë shfaqet një dritare që nuk mbyllet dhe nuk shkon pas të tjerave.

![Zgjedhja e gjuhës](01-language.png)

1. **Zgjidh gjuhën**: Italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά ose Shqip. Vlen për të gjithë programin dhe për aplikacionin në televizor (dërgohet në çdo Start); ndryshohet më vonë te skeda Cilësimet.

![Kushtet e përdorimit](02-terms.png)

1. **Lexo kushtet e përdorimit** në gjuhën e zgjedhur.
2. **Pranoj** aktivizohet vetëm pasi ta kesh rrëshqitur tekstin deri në fund. **Refuzoj** mbyll programin.

Pranimi ruhet: dritarja rishfaqet vetëm nëse ndryshon versioni i kushteve.

## 4. Lidhja e televizorit

Lidhja bëhet te skeda **Cilësimet**, kutia **Televizori me Wi-Fi · adb**.

![Lidhja e televizorit me Wi-Fi](13-config-wifi.png)

1. **IP E TELEVIZORIT**: adresa e gjetur në [kapitullin 2](#2-aktivizimi-i-korrigjimit-në-televizor).
2. **PORTA**: 5555 për *Korrigjimin e rrjetit*; me *Korrigjimin pa tel*, porta që shfaq televizori.
3. **Lidh** lidh televizorin. Herën e parë konfirmo në televizor *«Të lejohet korrigjimi?»*. Televizori shfaqet në menynë **PAJISJA** në krye.
4. **Shkëput** mbyll lidhjen (me monitorimin të ndalur).
5. **Nga USB në Wi-Fi**: nëse televizori është i lidhur me kabllo USB, lexon IP-në e tij, aktivizon korrigjimin e rrjetit në portën 5555 dhe lidhet me Wi-Fi; pastaj mund ta heqësh kabllon.
6. **Çifto** (korrigjimi pa tel i Android 11+): shkruaj **portën** dhe **kodin** që shfaq televizori te *Çifto pajisjen me kod çiftimi*, shtyp Çifto dhe pastaj **Lidh** me portën e korrigjimit pa tel (jo atë të çiftimit).
7. **Lidhu kur nis programi**: e rilidh televizorin sa herë që hap TVSnex.

Lidhja bëhet edhe me kabllo USB, nëse televizori ka një portë USB të përshtatshme për korrigjim: lidhe dhe shtyp **F5** (ose ↻ pranë menysë PAJISJA).

## 5. Cilësimet e tjera

Çdo shkarkim bëhet vetëm kur shtyp butonin e tij dhe ndalet me **Ndërprit**. Pas kësaj gjithçka punon pa rrjet.

- **ADB · Android Platform Tools** — **Shkarko / përditëso nga Google** vendos adb në dosjen `tools` të programit. Nëse mungon, TVSnex përdor atë të Android SDK.
- **Ekrani i televizorit · scrcpy** — **Shkarko / përditëso nga GitHub** shkarkon scrcpy, për butonin [Ekrani i televizorit](#16-ekrani-i-televizorit).

![Vendndodhja, baza e të dhënave dhe harta](14-config-position.png)

1. **⌖ Nga Windows (Wi-Fi/GPS)**: vendndodhja më e saktë. Përdor shërbimin e vendndodhjes së Windows në këtë PC, që ndodhet në të njëjtën shtëpi me televizorin (zakonisht brenda 100 m). Te *Cilësimet e Windows › Privatësia dhe siguria › Vendndodhja* duhet të jenë aktive shërbimet e vendndodhjes dhe qasja për aplikacionet e desktopit. Në nisjen e parë TVSnex e kërkon vetë; butoni **⌖** i hartës bën të njëjtën gjë.
2. **GJERËSIA, GJATËSIA dhe EMRI**: shkruaji me dorë dhe shtyp **Ruaj vendndodhjen**, ose klikim i djathtë në hartë › **Vendos këtu pozicionin tim**. **Zbulo nga IP-ja ime publike** është vetëm orientuese: mund të gabojë me dhjetëra kilometra.
3. **Baza e qyteteve të IP-ve**: **Shkarko / përditëso** (DB-IP City Lite, ~60 MB) ose **Zgjidh skedarin .mmdb…**. Duhet për të vizatuar destinacionet në hartë.
4. **Shkarko hartën**: harta në nivel qytetesh (Natural Earth 1:10m), shkarkohet një herë në `pc/data` dhe e vizaton programi, pa pllaka nga interneti. Pa të shihet harta bazë e përfshirë.
5. **Hartë e errët** ndryshon ngjyrat e hartës.

Më poshtë: **Organizatat e IP-ve** (DB-IP ASN Lite, për Grafin dhe kolonën Org / ASN), **Listat e reputacionit** (gjurmues, malware, Tor), **Detaje IP · intervalet cloud** dhe **çelësat API** opsionalë (VirusTotal, AbuseIPDB, Shodan, ipinfo.io), të ruajtur vetëm në PC.

![Agjenti, gjuha dhe përditësimet](15-config-agent.png)

1. **APK**: aplikacioni që instalohet në televizor. Bosh = ai i paracaktuar (`TVSnex.apk` në dosjen e projektit); **Shfleto…** për të zgjedhur një tjetër, pastaj **Ruaj**.
2. **Instalo tani**: e instalon menjëherë aplikacionin në televizor dhe jep me adb lejet (VPN e paraautorizuar, mbivendosje për ikonën, njoftime). Zakonisht nuk duhet: e bën Start.
3. **Çinstalo nga televizori**: heq aplikacionin pas një konfirmimi. TVSnex nuk e çinstalon kurrë vetë.
4. **Gjuha**: gjuha e programit dhe e aplikacionit në televizor.

**Përditësime › Kontrollo përditësimet** kontrollon, vetëm kur e shtyp, nëse ka version të ri; nuk shkarkon dhe nuk instalon asgjë.

## 6. Dritarja kryesore

![Dritarja kryesore](03-main.png)

1. **PAJISJA**: televizori i lidhur (↻ ose **F5** rifreskojnë listën). Djathtas, gjendja e monitorimit dhe lloji i lidhjes (Wi-Fi ose USB).
2. **▶ Start monitor** nis monitorimin; pastaj butoni bëhet **■ Stop monitor**. Me monitorimin të ndalur poshtë shfaqet **🗑 Pastro gjithçka**; gjatë monitorimit **🔖 Shënim**.
3. **📺 Ekrani i televizorit** shfaq ekranin e televizorit në PC (shih [kapitullin 16](#16-ekrani-i-televizorit)).
4. **Të dhënat:** **Eksporto CSV · JSON · pcapng**, **Raport HTML**, **Hap dosjen e eksportit**.
5. **📖 Manuali** hap këtë manual. Kutia e kërkimit (**Ctrl+F**) thekson përputhjet: **Enter** ose **F3** tjetrën, **Shift+Enter** të mëparshmen.
6. **Opsionet:** **Fshih pyetjet DNS**, **DNS i kundërt i IP-ve**, **Ndalo pamjen** (ngrin listat; të dhënat vazhdojnë të vijnë).
7. **Gjendja:** dritat ADB, DEVICE, AGENT, VPN dhe STREAM, jeshile kur ajo pjesë punon.
8. **Numëruesit:** Lidhjet, Destinacionet, Jo të besuara, Të besuara, Trafiku për sekondë.
9. **Skedat:** Cilësimet, Jo të besuara, Të besuara, Harta, Graf, Kronologji, DNS, Sinjalizime, Sesione.
10. **Filtro domenin, IP-në ose aplikacionin** (**Ctrl+F**) dhe menyja **RENDIT**.
11. **Detajet** e rreshtit të zgjedhur, me butonin **Detaje IP**.
12. **Regjistri** me mesazhet e programit.

## 7. Nisja dhe ndalimi i monitorimit

1. Lidh televizorin ([kapitulli 4](#4-lidhja-e-televizorit)): menyja PAJISJA tregon modelin e tij.
2. Shtyp **▶ Start monitor**. TVSnex instalon aplikacionin në televizor nëse mungon ose është version tjetër, i jep lejet dhe e nis.
3. Televizori shfaq për 5 sekonda **njoftimin** se monitorimi i rrjetit po fillon, me butonin **Anulo**. Pastaj nis VPN-ja lokale, aplikacioni minimizohet vetë dhe në televizor mbetet vetëm **ikona e vogël VPN poshtë majtas** (plus njoftimi).
4. Kur dritat e Gjendjes janë jeshile, lidhjet vijnë në lista. Përdore televizorin si zakonisht: ndrysho kanalin, hap aplikacione.
5. Shtyp **■ Stop monitor** për të përfunduar: monitorimi ndalet, ikona zhduket dhe aplikacioni në televizor mbyllet. **Aplikacioni mbetet i instaluar.** Sesioni ruhet te skeda Sesione.

Monitorimi ndalet edhe vetë, dhe aplikacioni mbyllet, nëse:

- lidhja me PC-në ndërpritet për më shumë se 30 sekonda (pa Wi-Fi, PC e fikur, program i mbyllur papritur);
- korrigjimi çaktivizohet në televizor;
- VPN-ja revokohet ose zëvendësohet nga një VPN tjetër;
- aplikacioni rrëzohet.

TVSnex **nuk e rinis kurrë vetë**: e shkruan në regjistër (*Monitorimi u ndal nga televizori*) dhe pret që të shtypësh sërish Start. Edhe mbyllja e programit e ndalon monitorimin në televizor.

## 8. Jo të besuara dhe Të besuara

Çdo destinacion (një domen, ose një IP kur emri nuk dihet) është në një nga dy listat: **Jo të besuara** (çdo destinacion i ri fillon këtu) dhe **Të besuara** (ato që i ke shënuar si të besuara).

![Destinacione jo të besuara](04-untrusted.png)

1. **✓ TRUST** e kalon destinacionin te lista Të besuara.
2. **Destinacioni**: domeni (nga TLS, HTTP ose DNS) ose IP-ja. Ngjyra tregon rrezikshmërinë ([kapitulli 9](#9-shkalla-e-rrezikshmërisë)).
3. **Aplikacioni**: aplikacioni i televizorit që u lidh. *Sistemi i televizorit (root)* janë programe vendase të televizorit (për shembull shfletuesi ose HbbTV), *Zgjidhësi DNS i sistemit* janë pyetjet DNS të Android.
4. **Rep.**: distinktivët *tracker*, *malware* ose *tor* nga listat e reputacionit.

Kolonat e tjera: IP të zgjidhura, Portat, Lidh., Trafiku, E para dhe E fundit, Org / ASN. Kliko titullin e një kolone për ta renditur.

![Destinacione të besuara](05-trusted.png)

1. **✕ UNTRUST** e kthen destinacionin te jo të besuarat.
2. **✕ Hiq besimin nga të gjitha** i kthen të gjitha, pas një konfirmimi (nuk zhbëhet).

Lista e të besuarave ruhet dhe vlen edhe për sesionet e mëpasshme.

## 9. Shkalla e rrezikshmërisë

Te lista Jo të besuara çdo rresht ka një ngjyrë. TVSnex mbledh pikë për çdo sinjal:

| Sinjali | Pikë |
|---|---|
| vetëm IP, pa emër | +1 |
| organizatë e panjohur (IP jo në bazën ASN) | +1 |
| vend i ndryshëm nga yti | +1 |
| DNS i enkriptuar (DoH/DoT) | +1 |
| portë e pazakontë (jo 80, 443, 53…) | +2 |
| ofrues VPN (orientues) | +3 |
| gjurmues / reklamë në listë | +4 |
| nyje dalëse Tor | +4 |
| malware në listë | +5 |

Sinjalet e përgjithshme arrijnë më së shumti 3 pikë; vjollcë e ndezur dhe vjollcë arrihen vetëm me listat e reputacionit:

**0 e bardhë · 1 e verdhë · 2 portokalli · 3 e kuqe · 4 vjollcë e ndezur · 5 vjollcë**

Te kutia Detajet, rreshti *rrezikshmëria* shpjegon cilat sinjale kanë kontribuar.

## 10. Detajet dhe Detaje IP

Zgjidh një rresht: kutia **Detajet** tregon nëse destinacioni është i besuar, lidhjet (dhe sa janë të hapura), protokollet, portat, IP-të me burimin e emrit, rrezikshmërinë dhe lidhjet e fundit. **Detaje IP** hap një dritare me gjithçka që mund të dihet për IP-në.

![Detaje IP](06-ip-detail.png)

1. Informacionet e mbledhura: domenet e para në këtë IP, PTR (DNS i kundërt), intervalet cloud (AWS, Google, Azure, Cloudflare…), RDAP / WHOIS, certifikata TLS (vetëm me *kontaktin aktiv* të lejuar te Cilësimet) dhe shërbimet me çelës API, nëse janë konfiguruar.
2. **Ruaj detajet** e ruan rezultatin në një skedar teksti. **Rifresko** i mbledh përsëri.

PTR, domenet, listat cloud dhe RDAP nuk kontaktojnë IP-në; certifikata TLS po (PC-ja lidhet me IP-në).

## 11. Harta

![Harta](07-map.png)

Televizori vizatohet në vendndodhjen tënde; prej andej nis një vijë drejt qytetit të çdo destinacioni: **jeshile** nëse është i besuar, me ngjyrën e rrezikshmërisë nëse nuk është. Trashësia rritet me trafikun; pikat me ngjyrë janë trafiku dalës, të bardhat ai hyrës.

1. **Legjenda**: numrat, shkalla e rrezikshmërisë dhe shpejtësia e trafikut.
2. **+ / −** zmadhimi (edhe me rrotën; tërhiq për ta lëvizur, klikim i dyfishtë për ta afruar).
3. **⌖** i kërkon Windows-it vendndodhjen tënde aktuale dhe e çon hartën atje. **⌂** kthehet te vendndodhja jote, **◯** tregon gjithë botën.
4. **◐** ngjyros vendet sipas trafikut të shkëmbyer.
5. **Të gjitha / Të besuara / Jo të besuara**: cilat destinacione vizatohen.
6. **✦ Vetëm lidhjet e reja**: që nga ai moment vetëm lidhjet që lindin më pas.
7. **Aplikacionet në hartë**: cilat aplikacione shfaqen (**Shfaqi të gjitha**, **Fshihi të gjitha**).

Klikim mbi një vijë ose pikë: detajet e destinacionit. Destinacionet e afërta grupohen në një top me numrin e IP-ve. Klikim i djathtë › **Vendos këtu pozicionin tim**. **⧉** e shkëput hartën në një dritare më vete.

## 12. Grafi

![Grafi](08-graph.png)

Grafi tregon kush flet me kë: **televizori → aplikacioni → organizata (ASN) → destinacioni**.

1. **Legjenda** dhe këshillat: klikim për të theksuar një nyje dhe fqinjët e saj, klikim i dyfishtë mbi një aplikacion ose organizatë për ta mbyllur ose hapur degën, tërhiq nyjet, rrota për zmadhim.
2. **Paraqitja**: **Hierarkik** (i paracaktuar), **Organik**, **Rrethor**, **Rrjetë**.

Nëpër lidhje rrjedhin impulset e trafikut si në hartë. Për organizatat duhet baza ASN (Cilësimet).

## 13. Kronologjia

![Kronologjia](09-timeline.png)

Bajtet për sekondë të çdo aplikacioni në kohë: mbi bosht trafiku hyrës (↓), poshtë tij ai dalës (↑). Shihet menjëherë cili aplikacion bën streaming dhe cili komunikon në sfond. Zgjidh dritaren (**2, 5, 15 ose 30 min**); kliko një zë të legjendës për ta fshehur ose shfaqur një aplikacion; kalo miun sipër për të lexuar vlerat.

## 14. DNS

![Pyetjet DNS](10-dns.png)

1. **Aplikacioni** që bëri pyetjen. Shumë duken të bëra nga *Zgjidhësi DNS i sistemit* të Android, jo nga aplikacioni.
2. **Domeni** i kërkuar, me llojin (A, AAAA, HTTPS…) dhe përgjigjet.
3. **Rezultati** dhe koha e përgjigjes.

Me DNS privat (DoT) aktiv në televizor pyetjet nuk shihen: domeni vjen gjithsesi nga TLS (SNI). **Zbraz** fshin listën.

## 15. Sinjalizimet

![Sinjalizimet](11-alerts.png)

1. **Lloji**: destinacion i ri jo i besuar, vend i ri, portë e pazakontë, gjurmues/malware, Tor/VPN, DNS i enkriptuar.
2. **Detaji** i ngjarjes (Aplikacioni, Destinacioni, IP dhe Porta në kolonat e tjera).
3. **Zbraz** fshin listën.

## 16. Ekrani i televizorit

**📺 Ekrani i televizorit** shfaq ekranin e televizorit në PC dhe të lejon ta komandosh me mi dhe tastierë, me scrcpy (shkarkoje më parë te Cilësimet). Punon edhe me Wi-Fi. Butonat lart dërgojnë tastet e Android: mbrapa, kreu, aplikacionet e fundit, ndezja, volumi. Në disa televizorë përmbajtja e mbrojtur e aplikacioneve të streaming-ut shfaqet e zezë. Shtyp sërish butonin (**Mbyll ekranin**) për ta mbyllur.

## 17. Sesionet, riprodhimi, shënimet dhe eksporti

Çdo monitorim, nga Start në Stop, ruhet si **sesion**.

![Sesionet](12-sessions.png)

1. **Televizorët dhe sesionet**: sesionet e ruajtura, të grupuara sipas televizorit, me fillimin, kohëzgjatjen, lidhjet, jo të besuarat, sinjalizimet dhe riprodhimin. Zgjidh një: djathtas shfaqen detajet.
2. **Krahaso**: zgjidh dy sesione me **Ctrl+klikim** dhe shtyp Krahaso: destinacionet e përbashkëta, të reja dhe të zhdukura, aplikacionet e reja, vendet e reja.
3. **▶ Rishiko** (me monitorimin të ndalur): të gjitha pamjet e riprodhojnë sesionin si drejtpërdrejt. Në shiritin poshtë: luaj/pauzë, shpejtësia 1x/10x/60x, rrëshqitësi i kohës me shënimet dhe **■ Dil nga riprodhimi**.
4. **Raport** krijon raportin HTML të sesionit të zgjedhur dhe e hap në shfletues (për PDF: *Printo › Ruaj si PDF*).

**🔖 Shënim** (gjatë monitorimit) shënon një moment me një shënim, për shembull «hapa Netflix», dhe një pamje të ekranit të televizorit.

**Eksporto CSV · JSON · pcapng** ruan lidhjet e sesionit (pcapng hapet me Wireshark, vetëm metadata). **🗑 Pastro gjithçka**, me monitorimin të ndalur, fshin të dhënat e sesionit aktual; sesionet e ruajtura dhe lista e të besuarave mbeten.

Harta, Grafi, Detajet dhe Aplikacionet në hartë kanë butonin **⧉**: paneli shkëputet në një dritare më vete (për shembull në një monitor të dytë). **⇲ Ngjite përsëri** e kthen në vend.

## 18. Regjistrat e ruajtur në televizor

Aplikacioni ruan edhe në televizor, në `/sdcard/Android/data/com.tvsnex.agent/files/logs/`:

- `connections-VVVVMMDD-oommss.csv` — një rresht për lidhje: ora, aplikacioni, emri i aplikacionit, protokolli, domeni, IP, porta, burimi i domenit;
- `events-VVVVMMDD-oommss.jsonl` — të gjitha ngjarjet, një për rresht.

Shkarkohen në PC me rreshtin e komandave: `python pc/tvsnex.py pull` (te `pc/logs/`). Skedarët rrotullohen në 20 MB dhe në televizor mbahen më së shumti 300 MB; çinstalimi i aplikacionit i fshin.

## 19. Info dhe licenca

Kliko **Info dhe licenca** në shiritin poshtë: versioni, autori, licenca (GPL-3.0), të dhënat dhe komponentët e palëve të treta me licencat e tyre, dhe **Kushtet e përdorimit**.

![Info dhe licenca](16-about.png)

## 20. Probleme të shpeshta

| Mesazhi | Çfarë të bësh |
|---|---|
| Asnjë televizor i lidhur | Cilësimet › Televizori me Wi-Fi › Lidh, me korrigjimin aktiv në televizor ([kapitulli 2](#2-aktivizimi-i-korrigjimit-në-televizor)); ose lidh kabllon USB dhe shtyp F5. |
| Televizori nuk është i autorizuar | Konfirmo në televizor «Të lejohet korrigjimi?» duke shënuar «Lejo gjithmonë nga ky kompjuter». |
| lidhja me … dështoi | Kontrollo IP-në e televizorit dhe që korrigjimi i rrjetit të jetë aktiv; televizori dhe PC-ja duhet të jenë në të njëjtin rrjet. Pas rinisjes së televizorit ndonjëherë korrigjimi i rrjetit duhet aktivizuar përsëri. |
| adb nuk u gjet | Cilësimet › ADB › Shkarko / përditëso nga Google. |
| VPN-ja nuk është aktive | Nëse shtype Anulo në televizor, shtyp Stop dhe pastaj Start. Nëse shfaqet një kërkesë për lidhje VPN, konfirmoje; nëse është aktive një VPN tjetër, çaktivizoje. |
| Monitorimi u ndal nga televizori | Monitorimi në televizor u ndal (lidhje e humbur, korrigjim i çaktivizuar, rrëzim): shtyp Start. |
| Ikona VPN nuk shfaqet | Cilësimet › Agjenti Android › Instalo tani (jep lejen e mbivendosjes), pastaj Start. |
| Aplikacioni «Sistemi i televizorit (root)» | Disa aplikacione të televizorit (për shembull RaiPlay ose HbbTV te Philips) punojnë në shfletuesin vendas të televizorit: Android nuk di të thotë cili aplikacion është, por domeni është i saktë. |
| Windows nuk e gjeti vendndodhjen | Aktivizo në Windows *Privatësia dhe siguria › Vendndodhja* (shërbimet e vendndodhjes dhe qasja për aplikacionet e desktopit), ose zgjidh vendndodhjen me klikim të djathtë në hartë. |
| Mungon baza e qyteteve | Cilësimet › Baza e qyteteve të IP-ve › Shkarko / përditëso. |
