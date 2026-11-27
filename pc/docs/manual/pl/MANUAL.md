# TVSnex — Podręcznik użytkownika

TVSnex pokazuje na żywo, z jakimi serwerami łączy się telewizor z Androidem, gdy go używasz: która aplikacja, jaka domena, jaki IP, w jakim kraju, z jakim ruchem. Telewizor łączy się z komputerem przez adb, przez Wi-Fi lub USB. Na telewizorze działa mała aplikacja (*agent*), która tworzy lokalny VPN i odczytuje tylko metadane połączeń: treść ruchu nigdy nie jest odszyfrowywana (bez MITM). Podczas monitorowania na telewizorze widać tylko małą ikonę VPN w lewym dolnym rogu; wszystko inne oglądasz na komputerze.

Pomarańczowe numery na obrazkach odpowiadają numerowanym listom w tekście.

## Spis treści

1. [Zanim zaczniesz](#1-zanim-zaczniesz)
2. [Włączanie debugowania na telewizorze](#2-włączanie-debugowania-na-telewizorze)
3. [Pierwsze uruchomienie: język i warunki użytkowania](#3-pierwsze-uruchomienie-język-i-warunki-użytkowania)
4. [Łączenie telewizora](#4-łączenie-telewizora)
5. [Pozostałe ustawienia](#5-pozostałe-ustawienia)
6. [Okno główne](#6-okno-główne)
7. [Uruchamianie i zatrzymywanie monitorowania](#7-uruchamianie-i-zatrzymywanie-monitorowania)
8. [Niezaufane i Zaufane](#8-niezaufane-i-zaufane)
9. [Skala zagrożenia](#9-skala-zagrożenia)
10. [Szczegóły i Szczegóły IP](#10-szczegóły-i-szczegóły-ip)
11. [Mapa](#11-mapa)
12. [Graf](#12-graf)
13. [Oś czasu](#13-oś-czasu)
14. [DNS](#14-dns)
15. [Alerty](#15-alerty)
16. [Ekran telewizora](#16-ekran-telewizora)
17. [Sesje, odtwarzanie, zakładki i eksport](#17-sesje-odtwarzanie-zakładki-i-eksport)
18. [Dzienniki zapisane na telewizorze](#18-dzienniki-zapisane-na-telewizorze)
19. [Informacje i licencje](#19-informacje-i-licencje)
20. [Częste problemy](#20-częste-problemy)

---

## 1. Zanim zaczniesz

Potrzebujesz:

- komputera z Windows i TVSnex, w tej samej sieci domowej co telewizor (Wi-Fi lub kabel);
- telewizora z Androidem (Android TV, Google TV lub przystawka z Androidem, Android 5.0 lub nowszy);
- włączonego **debugowania** na telewizorze (zob. [rozdział 2](#2-włączanie-debugowania-na-telewizorze)).

TVSnex niczego nie instaluje w systemie. Używa adb z własnego folderu `tools` (do pobrania w karcie Ustawienia) albo z Android SDK, jeśli jest już na komputerze.

## 2. Włączanie debugowania na telewizorze

Debugowanie włącza się raz, pilotem. Nazwy menu różnią się nieco w zależności od marki; poniżej najczęstsze ścieżki.

**Odblokowanie opcji programisty**

1. Otwórz **Ustawienia** (koło zębate w prawym górnym rogu ekranu głównego albo przycisk ustawień na pilocie).
2. Przejdź do **Ustawienia urządzenia › Informacje** (w Google TV: **System › Informacje**).
3. Zejdź do pozycji **Kompilacja** (lub *Kompilacja systemu Android TV*) i naciśnij **OK** siedem razy z rzędu. Pojawi się komunikat *Jesteś teraz programistą*.
4. Wróć: w **Ustawieniach urządzenia** (lub **System**) jest teraz pozycja **Opcje programisty**.

**Włączanie debugowania**

W **Opcjach programisty** włącz:

- **Debugowanie USB** — zawsze potrzebne, na wielu telewizorach także dla połączenia przez Wi-Fi;
- **Debugowanie sieciowe** (lub **Debugowanie ADB przez sieć**) — aby łączyć się przez Wi-Fi na porcie 5555;
- albo, na telewizorach z Androidem 11 lub nowszym, **Debugowanie bezprzewodowe**: telewizor pokazuje adres IP z portem, a w *Sparuj urządzenie za pomocą kodu parowania* drugi port i 6-cyfrowy kod.

**Jak znaleźć IP telewizora**

**Ustawienia › Sieć i internet** (lub **Sieć**): wybierz sieć telewizora; adres IP jest na stronie szczegółów (na przykład `192.168.1.50`). Na wielu telewizorach jest też w **Ustawienia urządzenia › Informacje › Stan**.

**Fire TV (Amazon)**: **Ustawienia › Mój Fire TV › Informacje**, naciśnij siedem razy nazwę urządzenia; potem włącz **Opcje programisty › Debugowanie ADB**.

Przy pierwszym połączeniu telewizor pyta **„Zezwolić na debugowanie?”** (lub *Zezwolić na debugowanie USB?*): zaznacz **Zawsze zezwalaj z tego komputera** i potwierdź pilotem. Bez potwierdzenia TVSnex widzi telewizor jako *nieautoryzowany*.

Gdy nie używasz już TVSnex, możesz wyłączyć debugowanie w tym samym menu: agent na telewizorze sam się wtedy zatrzyma.

## 3. Pierwsze uruchomienie: język i warunki użytkowania

Przy pierwszym uruchomieniu pojawia się okno, którego nie można zamknąć ani przesunąć pod inne.

![Wybór języka](01-language.png)

1. **Wybierz język**: Italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά lub Shqip. Dotyczy całego programu i aplikacji na telewizorze (przekazywany przy każdym Start); zmienisz go później w karcie Ustawienia.

![Warunki użytkowania](02-terms.png)

1. **Przeczytaj warunki użytkowania** w wybranym języku.
2. **Akceptuję** staje się aktywne dopiero po przewinięciu tekstu do końca. **Odrzucam** zamyka program.

Akceptacja jest zapisywana: okno wraca tylko wtedy, gdy zmieni się wersja warunków.

## 4. Łączenie telewizora

Połączenie ustawia się w karcie **Ustawienia**, w ramce **Telewizor przez Wi-Fi · adb**.

![Łączenie telewizora przez Wi-Fi](13-config-wifi.png)

1. **IP TELEWIZORA**: adres znaleziony w [rozdziale 2](#2-włączanie-debugowania-na-telewizorze).
2. **PORT**: 5555 dla *Debugowania sieciowego*; przy *Debugowaniu bezprzewodowym* port pokazany przez telewizor.
3. **Połącz** łączy telewizor. Za pierwszym razem potwierdź na telewizorze *„Zezwolić na debugowanie?”*. Telewizor pojawi się w menu **URZĄDZENIE** w nagłówku.
4. **Rozłącz** zamyka połączenie (przy zatrzymanym monitorowaniu).
5. **Z USB na Wi-Fi**: jeśli telewizor jest podłączony kablem USB, odczytuje jego IP, włącza debugowanie sieciowe na porcie 5555 i łączy się przez Wi-Fi; potem możesz odłączyć kabel.
6. **Sparuj** (debugowanie bezprzewodowe Androida 11+): wpisz **port** i **kod** pokazane przez telewizor w *Sparuj urządzenie za pomocą kodu parowania*, naciśnij Sparuj, a potem **Połącz** z portem debugowania bezprzewodowego (nie parowania).
7. **Łącz przy starcie programu**: łączy telewizor ponownie przy każdym otwarciu TVSnex.

Można też połączyć się kablem USB, jeśli telewizor ma port USB nadający się do debugowania: podłącz go i naciśnij **F5** (lub ↻ obok menu URZĄDZENIE).

## 5. Pozostałe ustawienia

Każde pobieranie odbywa się tylko po naciśnięciu jego przycisku i można je zatrzymać przyciskiem **Przerwij**. Potem wszystko działa bez sieci.

- **ADB · Android Platform Tools** — **Pobierz / aktualizuj od Google** umieszcza adb w folderze `tools` programu. Jeśli go brak, TVSnex używa adb z Android SDK.
- **Ekran telewizora · scrcpy** — **Pobierz / aktualizuj z GitHub** pobiera scrcpy dla przycisku [Ekran telewizora](#16-ekran-telewizora).

![Lokalizacja, baza danych i mapa](14-config-position.png)

1. **⌖ Z Windows (Wi-Fi/GPS)**: najdokładniejsza lokalizacja. Korzysta z usługi lokalizacji Windows tego komputera, który stoi w tym samym domu co telewizor (zwykle z dokładnością do 100 m). W *Ustawienia Windows › Prywatność i zabezpieczenia › Lokalizacja* muszą być włączone usługi lokalizacji i dostęp dla aplikacji klasycznych. Przy pierwszym uruchomieniu TVSnex sam o nią prosi; przycisk **⌖** na mapie robi to samo.
2. **SZEROKOŚĆ, DŁUGOŚĆ i NAZWA**: wpisz je ręcznie i naciśnij **Zapisz lokalizację**, albo kliknij prawym przyciskiem na mapie › **Ustaw tutaj moją pozycję**. **Wykryj z mojego publicznego IP** jest tylko orientacyjne: może się mylić o dziesiątki kilometrów.
3. **Baza miast dla IP**: **Pobierz / aktualizuj** (DB-IP City Lite, ~60 MB) albo **Wybierz plik .mmdb…**. Potrzebna do rysowania miejsc docelowych na mapie.
4. **Pobierz mapę**: mapa na poziomie miast (Natural Earth 1:10m), pobrana raz do `pc/data` i rysowana przez program, bez kafelków z internetu. Bez niej widać dołączoną mapę podstawową.
5. **Ciemna mapa** zmienia kolory mapy.

Niżej: **Organizacje adresów IP** (DB-IP ASN Lite, dla Grafu i kolumny Org / ASN), **Listy reputacji** (trackery, malware, Tor), **Szczegóły IP · zakresy chmurowe** oraz opcjonalne **klucze API** (VirusTotal, AbuseIPDB, Shodan, ipinfo.io), zapisywane tylko na komputerze.

![Agent, język i aktualizacje](15-config-agent.png)

1. **APK**: aplikacja instalowana na telewizorze. Puste = domyślna (`TVSnex.apk` w folderze projektu); **Przeglądaj…**, aby wybrać inną, potem **Zapisz**.
2. **Zainstaluj teraz**: od razu instaluje aplikację na telewizorze i nadaje przez adb uprawnienia (VPN wstępnie zatwierdzony, nakładka dla ikony, powiadomienia). Zwykle niepotrzebne: robi to Start.
3. **Odinstaluj z telewizora**: usuwa aplikację z telewizora po potwierdzeniu. TVSnex nigdy nie odinstalowuje jej sam.
4. **Język**: język programu i aplikacji na telewizorze.

**Aktualizacje › Sprawdź aktualizacje** sprawdza, tylko po naciśnięciu, czy jest nowa wersja; niczego nie pobiera ani nie instaluje.

## 6. Okno główne

![Okno główne](03-main.png)

1. **URZĄDZENIE**: podłączony telewizor (↻ lub **F5** odświeżają listę). Po prawej stan monitorowania i rodzaj połączenia (Wi-Fi lub USB).
2. **▶ Start monitor** uruchamia monitorowanie; potem przycisk zmienia się na **■ Stop monitor**. Przy zatrzymanym monitorowaniu pod nim pojawia się **🗑 Wyczyść wszystko**; w trakcie — **🔖 Zakładka**.
3. **📺 Ekran telewizora** pokazuje ekran telewizora na komputerze (zob. [rozdział 16](#16-ekran-telewizora)).
4. **Dane:** **Eksport CSV · JSON · pcapng**, **Raport HTML**, **Otwórz folder eksportu**.
5. **📖 Podręcznik** otwiera ten podręcznik. Pole wyszukiwania (**Ctrl+F**) podświetla wystąpienia: **Enter** lub **F3** następne, **Shift+Enter** poprzednie.
6. **Opcje:** **Ukryj zapytania DNS**, **Odwrotny DNS adresów IP**, **Wstrzymaj widok** (zamraża listy; dane nadal napływają).
7. **Stan:** kontrolki ADB, DEVICE, AGENT, VPN i STREAM, zielone, gdy dana część działa.
8. **Liczniki:** Połączenia, Miejsca docelowe, Niezaufane, Zaufane, Ruch na sekundę.
9. **Karty:** Ustawienia, Niezaufane, Zaufane, Mapa, Graf, Oś czasu, DNS, Alerty, Sesje.
10. **Filtruj domenę, IP lub aplikację** (**Ctrl+F**) i menu **SORTUJ**.
11. **Szczegóły** wybranego wiersza, z przyciskiem **Szczegóły IP**.
12. **Dziennik** z komunikatami programu.

## 7. Uruchamianie i zatrzymywanie monitorowania

1. Połącz telewizor ([rozdział 4](#4-łączenie-telewizora)): menu URZĄDZENIE pokazuje jego model.
2. Naciśnij **▶ Start monitor**. TVSnex instaluje aplikację na telewizorze, jeśli jej brak lub ma inną wersję, nadaje uprawnienia i ją uruchamia.
3. Telewizor przez 5 sekund pokazuje **ostrzeżenie**, że za chwilę rusza monitorowanie sieci, z przyciskiem **Anuluj**. Potem startuje lokalny VPN, aplikacja sama się minimalizuje i na telewizorze zostaje tylko mała **ikona VPN w lewym dolnym rogu** (oraz powiadomienie).
4. Gdy kontrolki Stanu są zielone, połączenia trafiają na listy. Używaj telewizora jak zwykle: zmieniaj kanały, otwieraj aplikacje.
5. Naciśnij **■ Stop monitor**, aby zakończyć: monitorowanie się zatrzymuje, ikona znika, a aplikacja na telewizorze się zamyka. **Aplikacja pozostaje zainstalowana.** Sesja zostaje zapisana w karcie Sesje.

Monitorowanie zatrzymuje się też samo, a aplikacja się zamyka, gdy:

- połączenie z komputerem zostanie przerwane na ponad 30 sekund (brak Wi-Fi, wyłączony komputer, nagle zamknięty program);
- debugowanie na telewizorze zostanie wyłączone;
- VPN zostanie cofnięty lub zastąpiony innym VPN;
- aplikacja ulegnie awarii.

TVSnex **nigdy nie uruchamia go ponownie sam**: zapisuje to w dzienniku (*Monitor zatrzymany przez telewizor*) i czeka, aż znowu naciśniesz Start. Zamknięcie programu również zatrzymuje monitorowanie na telewizorze.

## 8. Niezaufane i Zaufane

Każde miejsce docelowe (domena albo IP, gdy nazwa jest nieznana) jest na jednej z dwóch list: **Niezaufane** (każde nowe miejsce zaczyna tutaj) i **Zaufane** (oznaczone przez ciebie jako zaufane).

![Niezaufane miejsca docelowe](04-untrusted.png)

1. **✓ TRUST** przenosi miejsce docelowe na listę Zaufane.
2. **Miejsce docelowe**: domena (z TLS, HTTP lub DNS) albo IP. Kolor oznacza poziom zagrożenia ([rozdział 9](#9-skala-zagrożenia)).
3. **Aplikacja**: aplikacja telewizora, która się połączyła. *System telewizora (root)* to natywne programy telewizora (na przykład przeglądarka lub HbbTV), *Systemowy resolver DNS* to zapytania DNS Androida.
4. **Rep.**: odznaki *tracker*, *malware* lub *tor* z list reputacji.

Pozostałe kolumny: Rozwiązane IP, Porty, Poł., Ruch, Pierwsze i Ostatnie, Org / ASN. Kliknij tytuł kolumny, aby sortować.

![Zaufane miejsca docelowe](05-trusted.png)

1. **✕ UNTRUST** przenosi miejsce docelowe z powrotem do niezaufanych.
2. **✕ Cofnij zaufanie wszystkim** przenosi wszystkie, po potwierdzeniu (nie można cofnąć).

Lista zaufanych jest zapisywana i obowiązuje także w kolejnych sesjach.

## 9. Skala zagrożenia

Na liście Niezaufane każdy wiersz ma kolor. TVSnex dodaje punkty za każdy sygnał:

| Sygnał | Punkty |
|---|---|
| tylko IP, bez nazwy | +1 |
| nieznana organizacja (IP nieobecny w bazie ASN) | +1 |
| inny kraj niż twój | +1 |
| szyfrowany DNS (DoH/DoT) | +1 |
| nietypowy port (nie 80, 443, 53…) | +2 |
| dostawca VPN (orientacyjnie) | +3 |
| tracker / reklama z listy | +4 |
| węzeł wyjściowy Tor | +4 |
| malware z listy | +5 |

Sygnały ogólne dają najwyżej 3 punkty; fuksja i fiolet są możliwe tylko dzięki listom reputacji:

**0 biały · 1 żółty · 2 pomarańczowy · 3 czerwony · 4 fuksja · 5 fioletowy**

W ramce Szczegóły wiersz *zagrożenie* wyjaśnia, które sygnały się złożyły.

## 10. Szczegóły i Szczegóły IP

Wybierz wiersz: ramka **Szczegóły** pokazuje, czy miejsce docelowe jest zaufane, połączenia (i ile jest otwartych), protokoły, porty, adresy IP ze źródłem nazwy, poziom zagrożenia i ostatnie połączenia. **Szczegóły IP** otwiera okno ze wszystkim, co można ustalić o adresie IP.

![Szczegóły IP](06-ip-detail.png)

1. Zebrane informacje: domeny widziane na tym IP, PTR (odwrotny DNS), zakresy chmurowe (AWS, Google, Azure, Cloudflare…), RDAP / WHOIS, certyfikat TLS (tylko gdy *aktywny kontakt* jest dozwolony w Ustawieniach) oraz usługi z kluczem API, jeśli są skonfigurowane.
2. **Zapisz szczegóły** zapisuje wynik w pliku tekstowym. **Odśwież** zbiera ponownie.

PTR, domeny, listy chmurowe i RDAP nie kontaktują się z adresem IP; certyfikat TLS tak (komputer łączy się z IP).

## 11. Mapa

![Mapa](07-map.png)

Telewizor jest narysowany w twojej lokalizacji; stamtąd biegnie linia do miasta każdego miejsca docelowego: **zielona**, gdy zaufane, w kolorze zagrożenia, gdy niezaufane. Grubość rośnie z ruchem; kolorowe kropki to ruch wychodzący, białe przychodzący.

1. **Legenda**: liczby, skala zagrożenia i szybkość ruchu.
2. **+ / −** powiększenie (także kółkiem; przeciągnij, aby przesunąć, kliknij dwukrotnie, aby przybliżyć).
3. **⌖** pyta Windows o twoją bieżącą lokalizację i przenosi tam mapę. **⌂** wraca do twojej lokalizacji, **◯** pokazuje cały świat.
4. **◐** koloruje kraje według wymienionego ruchu.
5. **Wszystkie / Zaufane / Niezaufane**: które miejsca rysować.
6. **✦ Tylko nowe połączenia**: od tej chwili tylko połączenia, które powstaną później.
7. **Aplikacje na mapie**: które aplikacje pokazywać (**Pokaż wszystkie**, **Ukryj wszystkie**).

Kliknięcie linii lub punktu: szczegóły miejsca docelowego. Bliskie miejsca są grupowane w kulce z liczbą adresów IP. Prawy przycisk › **Ustaw tutaj moją pozycję**. **⧉** odłącza mapę do osobnego okna.

## 12. Graf

![Graf](08-graph.png)

Graf pokazuje, kto z kim rozmawia: **telewizor → aplikacja → organizacja (ASN) → miejsce docelowe**.

1. **Legenda** i wskazówki: kliknięcie wyróżnia węzeł i jego sąsiadów, dwuklik na aplikacji lub organizacji zwija lub rozwija gałąź, węzły można przeciągać, kółko powiększa.
2. **Układ**: **Hierarchiczny** (domyślny), **Organiczny**, **Kołowy**, **Siatka**.

Po połączeniach płyną impulsy ruchu jak na mapie. Do pokazania organizacji potrzebna jest baza ASN (Ustawienia).

## 13. Oś czasu

![Oś czasu](09-timeline.png)

Bajty na sekundę każdej aplikacji w czasie: nad osią ruch przychodzący (↓), pod nią wychodzący (↑). Od razu widać, która aplikacja strumieniuje, a która komunikuje się w tle. Wybierz okno (**2, 5, 15 lub 30 min**); kliknij pozycję legendy, aby ukryć lub pokazać aplikację; najedź myszą, aby odczytać wartości.

## 14. DNS

![Zapytania DNS](10-dns.png)

1. **Aplikacja**, która wysłała zapytanie. Wiele wygląda na wysłane przez *Systemowy resolver DNS* Androida, a nie przez aplikację.
2. **Domena**, o którą pytano, z typem (A, AAAA, HTTPS…) i odpowiedziami.
3. **Wynik** i czas odpowiedzi.

Przy włączonym na telewizorze prywatnym DNS (DoT) zapytań nie widać: domena i tak pochodzi z TLS (SNI). **Wyczyść** opróżnia listę.

## 15. Alerty

![Alerty](11-alerts.png)

1. **Typ**: nowe niezaufane miejsce docelowe, nowy kraj, nietypowy port, tracker/malware, Tor/VPN, szyfrowany DNS.
2. **Szczegóły** zdarzenia (Aplikacja, Miejsce docelowe, IP i Port w pozostałych kolumnach).
3. **Wyczyść** opróżnia listę.

## 16. Ekran telewizora

**📺 Ekran telewizora** pokazuje ekran telewizora na komputerze i pozwala sterować nim myszą i klawiaturą, przez scrcpy (najpierw pobierz go w Ustawieniach). Działa też przez Wi-Fi. Przyciski u góry wysyłają klawisze Androida: wstecz, ekran główny, ostatnie aplikacje, zasilanie, głośność. Na niektórych telewizorach chronione treści aplikacji streamingowych są czarne. Naciśnij przycisk ponownie (**Zamknij ekran**), aby go zamknąć.

## 17. Sesje, odtwarzanie, zakładki i eksport

Każde monitorowanie, od Start do Stop, zapisuje się jako **sesja**.

![Sesje](12-sessions.png)

1. **Telewizory i sesje**: zapisane sesje, pogrupowane według telewizora, z początkiem, czasem trwania, połączeniami, niezaufanymi, alertami i odtwarzaniem. Wybierz jedną: po prawej pojawią się szczegóły.
2. **Porównaj**: wybierz dwie sesje przez **Ctrl+klik** i naciśnij Porównaj: wspólne, nowe i zniknięte miejsca docelowe, nowe aplikacje, nowe kraje.
3. **▶ Odtwórz** (przy zatrzymanym monitorowaniu): wszystkie widoki odtwarzają sesję jak na żywo. Na dolnym pasku: odtwórz/pauza, prędkość 1x/10x/60x, suwak czasu z zakładkami i **■ Zakończ odtwarzanie**.
4. **Raport** tworzy raport HTML wybranej sesji i otwiera go w przeglądarce (PDF: *Drukuj › Zapisz jako PDF*).

**🔖 Zakładka** (w trakcie monitorowania) oznacza chwilę notatką, na przykład „otworzyłem Netflix”, i zrzutem ekranu telewizora.

**Eksport CSV · JSON · pcapng** zapisuje połączenia sesji (pcapng otwiera się w Wiresharku, tylko metadane). **🗑 Wyczyść wszystko**, przy zatrzymanym monitorowaniu, usuwa dane bieżącej sesji; zapisane sesje i lista zaufanych pozostają.

Mapa, Graf, Szczegóły i Aplikacje na mapie mają przycisk **⧉**: panel odłącza się do osobnego okna (na przykład na drugim monitorze). **⇲ Przypnij z powrotem** odkłada go na miejsce.

## 18. Dzienniki zapisane na telewizorze

Aplikacja zapisuje też na telewizorze, w `/sdcard/Android/data/com.tvsnex.agent/files/logs/`:

- `connections-RRRRMMDD-ggmmss.csv` — jeden wiersz na połączenie: czas, aplikacja, nazwa aplikacji, protokół, domena, IP, port, źródło domeny;
- `events-RRRRMMDD-ggmmss.jsonl` — wszystkie zdarzenia, jedno w wierszu.

Pobierzesz je na komputer z wiersza poleceń: `python pc/tvsnex.py pull` (do `pc/logs/`). Pliki rotują co 20 MB, a na telewizorze zostaje najwyżej 300 MB; odinstalowanie aplikacji je usuwa.

## 19. Informacje i licencje

Kliknij **Informacje i licencje** na dolnym pasku: wersja, autor, licencja (GPL-3.0), dane i komponenty zewnętrzne z ich licencjami oraz **Warunki użytkowania**.

![Informacje i licencje](16-about.png)

## 20. Częste problemy

| Komunikat | Co zrobić |
|---|---|
| Brak podłączonego telewizora | Ustawienia › Telewizor przez Wi-Fi › Połącz, z włączonym debugowaniem na telewizorze ([rozdział 2](#2-włączanie-debugowania-na-telewizorze)); albo podłącz kabel USB i naciśnij F5. |
| Telewizor nieautoryzowany | Potwierdź na telewizorze „Zezwolić na debugowanie?”, zaznaczając „Zawsze zezwalaj z tego komputera”. |
| połączenie z … nie powiodło się | Sprawdź IP telewizora i czy debugowanie sieciowe jest włączone; telewizor i komputer muszą być w tej samej sieci. Po restarcie telewizora debugowanie sieciowe czasem trzeba włączyć ponownie. |
| nie znaleziono adb | Ustawienia › ADB › Pobierz / aktualizuj od Google. |
| VPN nie jest aktywny | Jeśli na telewizorze naciśnięto Anuluj, naciśnij Stop, a potem Start. Jeśli pojawi się prośba o połączenie VPN, potwierdź ją; jeśli działa inny VPN, wyłącz go. |
| Monitor zatrzymany przez telewizor | Monitorowanie na telewizorze się zatrzymało (utracone połączenie, wyłączone debugowanie, awaria): naciśnij Start. |
| Ikona VPN się nie pojawia | Ustawienia › Agent Android › Zainstaluj teraz (nadaje uprawnienie nakładki), potem Start. |
| Aplikacja „System telewizora (root)” | Niektóre aplikacje telewizora (na przykład RaiPlay lub HbbTV na Philipsie) działają w natywnej przeglądarce telewizora: Android nie potrafi powiedzieć, która to aplikacja, ale domena jest poprawna. |
| Windows nie wykrył lokalizacji | Włącz w Windows *Prywatność i zabezpieczenia › Lokalizacja* (usługi lokalizacji i dostęp dla aplikacji klasycznych) albo wybierz lokalizację prawym przyciskiem na mapie. |
| Brak bazy miast | Ustawienia › Baza miast dla IP › Pobierz / aktualizuj. |
