# TVSnex — User manual

TVSnex shows, in real time, which servers an Android TV connects to while you use it: which app, which domain, which IP, in which country, with how much traffic. The TV connects to the PC with adb, over Wi-Fi or USB. A small app (the *agent*) runs on the TV, creates a local VPN and reads only connection metadata: traffic content is never decrypted (no MITM). While monitoring, only a small VPN icon in the bottom-left corner stays on the TV; everything else is viewed on the PC.

The orange numbers on the pictures match the numbered lists in the text.

## Contents

1. [Before you start](#1-before-you-start)
2. [Turning on debugging on the TV](#2-turning-on-debugging-on-the-tv)
3. [First launch: language and terms of use](#3-first-launch-language-and-terms-of-use)
4. [Connecting the TV](#4-connecting-the-tv)
5. [More settings](#5-more-settings)
6. [The main window](#6-the-main-window)
7. [Starting and stopping the monitor](#7-starting-and-stopping-the-monitor)
8. [Untrusted and Trusted](#8-untrusted-and-trusted)
9. [The danger scale](#9-the-danger-scale)
10. [Details and IP detail](#10-details-and-ip-detail)
11. [Map](#11-map)
12. [Graph](#12-graph)
13. [Timeline](#13-timeline)
14. [DNS](#14-dns)
15. [Alerts](#15-alerts)
16. [TV screen](#16-tv-screen)
17. [Sessions, replay, bookmarks and export](#17-sessions-replay-bookmarks-and-export)
18. [Logs saved on the TV](#18-logs-saved-on-the-tv)
19. [Info and licenses](#19-info-and-licenses)
20. [Troubleshooting](#20-troubleshooting)

---

## 1. Before you start

You need:

- a Windows PC with TVSnex, on the same home network as the TV (Wi-Fi or cable);
- an Android TV (Android TV, Google TV or an Android box, Android 5.0 or later);
- **debugging** turned on on the TV (see [chapter 2](#2-turning-on-debugging-on-the-tv)).

TVSnex installs nothing on the system. It uses adb from its own `tools` folder (downloadable from the Settings tab) or the Android SDK one, if it is already on the PC.

## 2. Turning on debugging on the TV

Debugging is turned on once, with the remote. Menu names vary a little between brands; below are the most common paths.

**Unlocking Developer options**

1. Open **Settings** (the gear at the top right of the home screen, or the settings key on the remote).
2. Go to **Device preferences › About** (on Google TV: **System › About**).
3. Scroll down to **Build** (or *Android TV OS build*) and press **OK** seven times in a row. The message *You are now a developer* appears.
4. Go back: **Device preferences** (or **System**) now has a **Developer options** entry.

**Turning on debugging**

In **Developer options** turn on:

- **USB debugging** — always needed, on many TVs also for the Wi-Fi connection;
- **Network debugging** (or **ADB debugging over network**) — to connect over Wi-Fi on port 5555;
- alternatively, on TVs with Android 11 or later, **Wireless debugging**: the TV shows an IP address with a port and, with *Pair device with pairing code*, a second port and a 6-digit code.

**Finding the TV's IP**

**Settings › Network & Internet** (or **Network**): choose the network the TV is on; the IP address is on the details page (for example `192.168.1.50`). On many TVs it is also in **Device preferences › About › Status**.

**Fire TV (Amazon)**: **Settings › My Fire TV › About**, press the device name seven times; then turn on **Developer options › ADB debugging**.

On the first connection the TV asks **"Allow debugging?"** (or *Allow USB debugging?*): tick **Always allow from this computer** and confirm with the remote. Until you confirm, TVSnex sees the TV as *unauthorized*.

When you no longer use TVSnex you can turn debugging off in the same menu: the agent on the TV stops by itself as soon as debugging is turned off.

## 3. First launch: language and terms of use

On first launch a window appears that cannot be closed or moved behind the others.

![Language choice](01-language.png)

1. **Choose the language** among Italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά and Shqip. It applies to the whole program and to the app on the TV (it is passed on every Start); you can change it later in the Settings tab.

![Terms of use](02-terms.png)

1. **Read the terms of use**, in the chosen language.
2. **I accept** becomes active only after scrolling the text to the end. **I decline** closes the program.

Acceptance is saved: the window only comes back if the terms change version.

## 4. Connecting the TV

The connection is made in the **Settings** tab, **TV over Wi-Fi · adb** box.

![Connecting the TV over Wi-Fi](13-config-wifi.png)

1. **TV IP**: the address found in [chapter 2](#2-turning-on-debugging-on-the-tv).
2. **PORT**: 5555 for *Network debugging*; with *Wireless debugging*, the port shown by the TV.
3. **Connect** connects the TV. The first time, confirm *"Allow debugging?"* on the TV. The TV appears in the **DEVICE** menu in the header.
4. **Disconnect** closes the connection (with the monitor stopped).
5. **USB to Wi-Fi**: if the TV is connected with a USB cable, it reads its IP, turns on network debugging on port 5555 and connects over Wi-Fi; then you can unplug the cable.
6. **Pair** (Android 11+ wireless debugging): enter the **port** and **code** the TV shows in *Pair device with pairing code*, press Pair, then **Connect** with the wireless debugging port (not the pairing one).
7. **Connect when the program starts**: reconnects the TV every time you open TVSnex.

You can also connect with a USB cable, if the TV has a USB port suitable for debugging: plug it in and press **F5** (or ↻ next to the DEVICE menu).

## 5. More settings

Every download happens only when you press its button and can be stopped with **Cancel**. After downloading, everything works offline.

- **ADB · Android Platform Tools** — **Download / update from Google** puts adb in the program's `tools` folder. If it is missing, TVSnex uses the Android SDK one.
- **TV screen · scrcpy** — **Download / update from GitHub** downloads scrcpy, for the [TV screen](#16-tv-screen) button.

![Location, database and map](14-config-position.png)

1. **⌖ From Windows (Wi-Fi/GPS)**: the most accurate location. It uses the Windows location service of this PC, which is in the same home as the TV (usually within 100 m). In *Windows Settings › Privacy & security › Location*, location services and access for desktop apps must be on. On first launch TVSnex asks for it by itself; the map's **⌖** button does the same.
2. **LATITUDE, LONGITUDE and NAME**: enter them by hand and press **Save position**, or right-click the map › **Set my position here**. **Detect from my public IP** is only indicative: it can be off by tens of kilometres.
3. **IP city database**: **Download / update** (DB-IP City Lite, ~60 MB) or **Choose .mmdb file…**. It is needed to draw destinations on the map.
4. **Download map**: the city-level map (Natural Earth 1:10m), downloaded once into `pc/data` and drawn by the program, with no tiles from the internet. Without it, the included base map is shown.
5. **Dark map** changes the map colours.

Further down: **IP organizations** (DB-IP ASN Lite, for the Graph and the Org / ASN column), **Reputation lists** (trackers, malware, Tor), **IP detail · cloud ranges** and the optional **API keys** (VirusTotal, AbuseIPDB, Shodan, ipinfo.io), saved only on the PC.

![Agent, language and updates](15-config-agent.png)

1. **APK**: the app to install on the TV. Empty = the default one (`TVSnex.apk` in the project folder); **Browse…** to choose another, then **Save**.
2. **Install now**: installs the app on the TV right away and grants the permissions via adb (pre-authorized VPN, overlay for the icon, notifications). Usually not needed: Start does it.
3. **Uninstall from the TV**: removes the app from the TV, after a confirmation. TVSnex never uninstalls it by itself.
4. **Language**: the language of the program and of the app on the TV.

**Updates › Check for updates** checks, only when you press it, whether a new version exists; it downloads and installs nothing.

## 6. The main window

![Main window](03-main.png)

1. **DEVICE**: the connected TV (↻ or **F5** refresh the list). On the right, the monitor state and the connection type (Wi-Fi or USB).
2. **▶ Start monitor** starts the monitor; while running it becomes **■ Stop monitor**. With the monitor stopped, **🗑 Clear everything** appears below; while running, **🔖 Bookmark**.
3. **📺 TV screen** shows the TV screen on the PC (see [chapter 16](#16-tv-screen)).
4. **Data:** **Export CSV · JSON · pcapng**, **HTML report**, **Open export folder**.
5. **📖 Manual** opens this manual. The search box (**Ctrl+F**) highlights matches: **Enter** or **F3** next, **Shift+Enter** previous.
6. **Options:** **Hide DNS queries**, **Reverse DNS of IPs**, **Pause view** (freezes the lists; data keeps arriving).
7. **Status:** the ADB, DEVICE, AGENT, VPN and STREAM lights, green when that part works.
8. **Counters:** Connections, Destinations, Untrusted, Trusted, Traffic per second.
9. **Tabs:** Settings, Untrusted, Trusted, Map, Graph, Timeline, DNS, Alerts, Sessions.
10. **Filter domain, IP or app** (**Ctrl+F**) and the **SORT** menu.
11. **Details** of the selected row, with the **IP detail** button.
12. **Log** with the program's messages.

## 7. Starting and stopping the monitor

1. Connect the TV ([chapter 4](#4-connecting-the-tv)): the DEVICE menu shows its model.
2. Press **▶ Start monitor**. TVSnex installs the app on the TV if it is missing or a different version, grants its permissions and launches it.
3. The TV shows for 5 seconds the **warning** that network monitoring is about to start, with a **Cancel** button. Then the local VPN starts, the app minimizes itself and only the small **VPN icon in the bottom-left corner** (plus the notification) stays on the TV.
4. When the Status lights are green, connections arrive in the lists. Use the TV as usual: change channel, open apps.
5. Press **■ Stop monitor** to finish: monitoring stops, the icon disappears and the app on the TV closes. **The app stays installed.** The session is saved in the Sessions tab.

Monitoring also stops by itself, and the app on the TV closes, if:

- the link with the PC is lost for more than 30 seconds (Wi-Fi down, PC off, program killed);
- debugging is turned off on the TV;
- the VPN is revoked or another VPN takes its place;
- the app crashes.

TVSnex **never restarts it by itself**: it writes it in the Log (*Monitor stopped by the TV*) and waits for you to press Start again. Closing the program also stops monitoring on the TV.

## 8. Untrusted and Trusted

Every destination (a domain, or an IP when the name is unknown) is in one of two lists: **Untrusted** (every new destination starts here) and **Trusted** (the ones you marked as trusted).

![Untrusted destinations](04-untrusted.png)

1. **✓ TRUST** moves the destination to the Trusted list.
2. **Destination**: the domain (from TLS, HTTP or DNS) or the IP. The colour shows the danger level ([chapter 9](#9-the-danger-scale)).
3. **App**: the TV app that connected. *TV system (root)* are native TV programs (for example the TV browser or HbbTV), *System DNS resolver* are Android's DNS queries.
4. **Rep.**: *tracker*, *malware* or *tor* badges from the reputation lists.

The other columns: Resolved IPs, Ports, Conn, Traffic, First and Last, Org / ASN. Click a column title to sort.

![Trusted destinations](05-trusted.png)

1. **✕ UNTRUST** moves the destination back to untrusted.
2. **✕ Untrust all** moves them all back, after a confirmation (cannot be undone).

The trusted list is saved and also applies to later sessions.

## 9. The danger scale

In the Untrusted list every row has a colour. TVSnex adds points for each signal:

| Signal | Points |
|---|---|
| IP only, no name | +1 |
| unknown organization (IP not in the ASN database) | +1 |
| country different from yours | +1 |
| encrypted DNS (DoH/DoT) | +1 |
| unusual port (not 80, 443, 53…) | +2 |
| VPN provider (indicative) | +3 |
| listed tracker / advertising | +4 |
| Tor exit node | +4 |
| listed malware | +5 |

Generic signals reach at most 3 points; fuchsia and purple are reached only with the reputation lists:

**0 white · 1 yellow · 2 orange · 3 red · 4 fuchsia · 5 purple**

In the Details box the *risk* line explains which signals contributed.

## 10. Details and IP detail

Select a row: the **Details** box shows whether the destination is trusted, the connections (and how many are open), protocols, ports, the IPs with the name source, the danger level and the latest connections. **IP detail** opens a window with everything that can be known about the IP.

![IP detail](06-ip-detail.png)

1. The collected information: domains seen on this IP, PTR (reverse DNS), cloud ranges (AWS, Google, Azure, Cloudflare…), RDAP / WHOIS, TLS certificate (only with *active contact* allowed in Settings) and the API-key services, if configured.
2. **Save detail** saves the result to a text file. **Refresh** collects again.

PTR, domains, cloud lists and RDAP do not contact the IP; the TLS certificate does (the PC connects to the IP).

## 11. Map

![Map](07-map.png)

The TV is drawn at your location; from there a line goes to the city of each destination: **green** if trusted, coloured by danger level if untrusted. The thickness grows with traffic; coloured dots are outgoing traffic, white ones incoming.

1. **Legend**: counts, danger scale and traffic speed.
2. **+ / −** zoom (also with the wheel; drag to move, double-click to zoom in).
3. **⌖** asks Windows for your current location and takes the map there. **⌂** goes back to your location, **◯** shows the whole world.
4. **◐** colours countries by exchanged traffic.
5. **All / Trusted / Untrusted**: which destinations to draw.
6. **✦ New connections only**: from that moment it shows only connections that start afterwards.
7. **Apps on the map**: choose which apps to show (**Show all**, **Hide all**).

Click a line or a point: the destination's details. Nearby destinations are grouped in a ball with the number of IPs. Right-click › **Set my position here**. **⧉** detaches the map into a separate window.

## 12. Graph

![Graph](08-graph.png)

The graph shows who talks to whom: **TV → app → organization (ASN) → destination**.

1. **Legend** and hints: click to highlight a node and its neighbours, double-click an app or organization to collapse or expand the branch, drag nodes, wheel to zoom.
2. **Layout**: **Hierarchical** (default), **Organic**, **Circular**, **Grid**.

Traffic pulses flow along the links as on the map. The ASN database (Settings) is needed to see organizations.

## 13. Timeline

![Timeline](09-timeline.png)

Bytes per second of each app over time: above the axis incoming traffic (↓), below it outgoing (↑). You see at once which app downloads (streaming) and which talks in the background. Choose the window (**2, 5, 15 or 30 min**); click a legend entry to hide or show an app; hover to read the values.

## 14. DNS

![DNS queries](10-dns.png)

1. **App** that made the query. Many appear as made by Android's *System DNS resolver*, not by the app.
2. **Domain** looked up, with type (A, AAAA, HTTPS…) and answers.
3. **Result** and response time.

With private DNS (DoT) on the TV the queries are not visible: the domain still comes from TLS (SNI). **Clear** empties the list.

## 15. Alerts

![Alerts](11-alerts.png)

1. **Type**: new untrusted destination, new country, unusual port, tracker/malware, Tor/VPN, encrypted DNS.
2. **Detail** of the event (with App, Destination, IP and Port in the other columns).
3. **Clear** empties the list.

## 16. TV screen

**📺 TV screen** shows the TV screen on the PC and lets you control it with mouse and keyboard, using scrcpy (download it first from Settings). It also works over Wi-Fi. The buttons at the top send the Android keys: back, home, recent apps, power, volume. On some TVs protected content from streaming apps appears black. Press the button again (**Close screen**) to close it.

## 17. Sessions, replay, bookmarks and export

Every monitoring run, from Start to Stop, is saved as a **session**.

![Sessions](12-sessions.png)

1. **TV and sessions**: the saved sessions, grouped by TV, with start, duration, connections, untrusted, alerts and replay. Select one: the detail appears on the right.
2. **Compare**: select two sessions with **Ctrl+click** and press Compare: destinations in common, new and gone, new apps, new countries.
3. **▶ Replay** (with the monitor stopped): all views go through the session as if live. In the bar at the bottom: play/pause, speed 1x/10x/60x, the time slider with bookmarks and **■ Exit replay**.
4. **Report** creates the HTML report of the selected session and opens it in the browser (for a PDF: *Print › Save as PDF*).

**🔖 Bookmark** (while running) marks a moment with a note, for example "opened Netflix", and a screenshot of the TV.

**Export CSV · JSON · pcapng** saves the session's connections (pcapng opens in Wireshark, metadata only). **🗑 Clear everything**, with the monitor stopped, deletes the current session's data; saved sessions and the trusted list stay.

Map, Graph, Details and Apps on the map have the **⧉** button: the panel detaches into a separate window (for example on a second monitor). **⇲ Dock again** puts it back.

## 18. Logs saved on the TV

The app also saves logs on the TV, in `/sdcard/Android/data/com.tvsnex.agent/files/logs/`:

- `connections-YYYYMMDD-hhmmss.csv` — one row per connection: time, app, app name, protocol, domain, IP, port, domain source;
- `events-YYYYMMDD-hhmmss.jsonl` — all events, one per line.

Download them to the PC with the command line: `python pc/tvsnex.py pull` (into `pc/logs/`). Files rotate at 20 MB and at most 300 MB are kept on the TV; uninstalling the app deletes them.

## 19. Info and licenses

Click **Info and licenses** in the bottom bar: version, author, license (GPL-3.0), third-party data and components with their licenses, and the **Terms of use**.

![Info and licenses](16-about.png)

## 20. Troubleshooting

| Message | What to do |
|---|---|
| No TV connected | Settings › TV over Wi-Fi › Connect, with debugging on on the TV ([chapter 2](#2-turning-on-debugging-on-the-tv)); or plug in the USB cable and press F5. |
| TV not authorized | Confirm "Allow debugging?" on the TV, ticking "Always allow from this computer". |
| connection to … failed | Check the TV's IP and that network debugging is on; TV and PC must be on the same network. After a TV restart, network debugging sometimes has to be turned on again. |
| adb not found | Settings › ADB › Download / update from Google. |
| The VPN is not active | If you pressed Cancel on the TV, press Stop and then Start. If a VPN connection request appears, confirm it; if another VPN is active, turn it off. |
| Monitor stopped by the TV | Monitoring on the TV stopped (link lost, debugging off, crash): press Start. |
| The VPN icon does not appear | Settings › Android agent › Install now (grants the overlay permission), then Start. |
| App "TV system (root)" | Some TV apps (for example RaiPlay or HbbTV on Philips) run in the TV's native browser: Android cannot tell which app it is, but the domain is correct. |
| Location not detected by Windows | In Windows turn on *Privacy & security › Location* (location services and access for desktop apps), or pick the location with a right-click on the map. |
| City database missing | Settings › IP city database › Download / update. |
