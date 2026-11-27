#!/usr/bin/env python3
# TVSnex — screenshot del manuale.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Rifà gli screenshot del manuale (docs/manual/<lingua>/*.png), con numeri e frecce.

    python tools/make_manual.py                          # tutte le lingue
    python tools/make_manual.py --lang it,en             # solo alcune
    python tools/make_manual.py --only 03-main           # solo alcuni screenshot, gli altri restano
    python tools/make_manual.py --data C:\\percorso\\data  # database DB-IP e mappa da un'altra cartella

Ripreso da PCSnex (stesso autore). Niente catture dello schermo: ogni finestra di TVSnex è resa
invisibile (trasparenza 0, i clic passano attraverso, non prende il fuoco) e la sua immagine si legge
con PrintWindow, cioè dal contenuto della finestra stessa. Le finestre degli altri programmi, il desktop
e le notifiche non possono comparire.

Ogni lingua gira in un processo a parte con una cartella di lavoro temporanea: config.json, trusted.json,
le sessioni e le catture vere non vengono toccati. I dati sono inventati e nessuna richiesta esce dal PC:
TV, connessioni, DNS, posizione (Milano) e Dettaglio IP sono simulati, adb non viene usato.
Per città e organizzazioni servono i database DB-IP (tab Config > Scarica, oppure --data).
I numeri sulle immagini corrispondono agli elenchi numerati di MANUAL.md.
"""
from __future__ import annotations

import argparse
import ctypes
import json
import math
import os
import random
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from ctypes import wintypes
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # pc/
OUT = ROOT / "docs" / "manual"
LANGS = ("it", "en", "de", "fr", "es", "nl", "pl", "el", "sq")
W, H = 1400, 1000
MARK = (245, 158, 11)          # ambra: si vede sul tema scuro e non si confonde con i colori del programma
MARK_TEXT = (17, 17, 17)
TV_SERIAL = "192.168.1.50:5555"
TV_MODEL = "Android TV"


# ============================================================================ numeri e frecce
def annotate(img, marks):
    """marks: [(numero, (x, y) bersaglio, (dx, dy) posizione del numero rispetto al bersaglio)]."""
    from PIL import ImageDraw, ImageFont
    img = img.convert("RGB")
    d = ImageDraw.Draw(img)
    font = None
    for name in ("arialbd.ttf", "segoeuib.ttf", "DejaVuSans-Bold.ttf"):
        try:
            font = ImageFont.truetype(name, 15)
            break
        except OSError:
            continue
    font = font or ImageFont.load_default()
    r = 13
    for num, (tx, ty), (dx, dy) in marks:
        bx = min(max(tx + dx, r + 2), img.width - r - 3)
        by = min(max(ty + dy, r + 2), img.height - r - 3)
        dist = math.hypot(tx - bx, ty - by)
        if dist > r + 6:
            ux, uy = (tx - bx) / dist, (ty - by) / dist
            sx, sy = bx + ux * r, by + uy * r
            ex, ey = tx - ux * 2, ty - uy * 2
            for width, col in ((6, (0, 0, 0)), (3, MARK)):
                d.line((sx, sy, ex, ey), fill=col, width=width)
            ah, aw = 11, 6
            px, py = -uy, ux
            left = (ex - ux * ah + px * aw, ey - uy * ah + py * aw)
            right = (ex - ux * ah - px * aw, ey - uy * ah - py * aw)
            d.polygon([(ex, ey), left, right], fill=MARK, outline=(0, 0, 0))
        d.ellipse((bx - r - 1, by - r - 1, bx + r + 1, by + r + 1), fill=(0, 0, 0))
        d.ellipse((bx - r, by - r, bx + r, by + r), fill=MARK)
        text = str(num)
        tb = d.textbbox((0, 0), text, font=font)
        d.text((bx - (tb[2] - tb[0]) / 2 - tb[0], by - (tb[3] - tb[1]) / 2 - tb[1]), text, fill=MARK_TEXT, font=font)
    return img


def save_png(img, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").quantize(colors=256, method=2, dither=0).save(path, optimize=True)


# ============================================================================ finestre invisibili e cattura
u32 = ctypes.windll.user32 if os.name == "nt" else None
g32 = ctypes.windll.gdi32 if os.name == "nt" else None


def _hwnd(win) -> int:
    return u32.GetParent(win.winfo_id()) or win.winfo_id()


def make_invisible(win) -> None:
    """Trasparenza 0, clic che passano attraverso, mai il fuoco: sullo schermo non si vede e non disturba."""
    try:
        win.attributes("-alpha", 0.0)
        win.update_idletasks()
        hwnd = _hwnd(win)
        ex = u32.GetWindowLongW(hwnd, -20)
        u32.SetWindowLongW(hwnd, -20, ex | 0x00080000 | 0x00000020 | 0x08000000)   # LAYERED, TRANSPARENT, NOACTIVATE
    except Exception:  # noqa: BLE001
        pass


class _BIH(ctypes.Structure):
    _fields_ = [("biSize", wintypes.DWORD), ("biWidth", wintypes.LONG), ("biHeight", wintypes.LONG),
                ("biPlanes", wintypes.WORD), ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
                ("biSizeImage", wintypes.DWORD), ("a", wintypes.LONG), ("b", wintypes.LONG), ("c", wintypes.DWORD),
                ("d", wintypes.DWORD)]


def capture(win):
    """Immagine della finestra (solo lei) con PrintWindow; ritorna (immagine, (x, y) dell'angolo sullo schermo)."""
    from PIL import Image
    win.update()
    hwnd = _hwnd(win)
    r = wintypes.RECT()
    u32.GetWindowRect(hwnd, ctypes.byref(r))
    w, h = r.right - r.left, r.bottom - r.top
    hdc = u32.GetWindowDC(hwnd)
    mem = g32.CreateCompatibleDC(hdc)
    bmp = g32.CreateCompatibleBitmap(hdc, w, h)
    old = g32.SelectObject(mem, bmp)
    u32.PrintWindow(hwnd, mem, 2)                 # PW_RENDERFULLCONTENT
    bih = _BIH(ctypes.sizeof(_BIH), w, -h, 1, 32, 0, 0, 0, 0, 0, 0)
    buf = ctypes.create_string_buffer(w * h * 4)
    g32.GetDIBits(mem, bmp, 0, h, buf, ctypes.byref(bih), 0)
    g32.SelectObject(mem, old)
    g32.DeleteObject(bmp)
    g32.DeleteDC(mem)
    u32.ReleaseDC(hwnd, hdc)
    return Image.frombuffer("RGB", (w, h), buf, "raw", "BGRX", 0, 1).copy(), (r.left, r.top)


# ============================================================================ dati inventati: una TV in salotto
# pacchetto, nome mostrato dall'agent
APPS = {
    "com.netflix.ninja": "Netflix",
    "com.google.android.youtube.tv": "YouTube",
    "com.amazon.amazonvideo.livingroom": "Prime Video",
    "com.disney.disneyplus": "Disney+",
    "it.rainet.androidtv": "RaiPlay",
    "com.google.android.apps.mediashell": "Google Cast",
    "com.google.android.gms|com.google.android.gsf": "Google Play Services",
    "root": "Sistema TV (root)",
    "android.dns": "Resolver DNS di sistema",
}
# nomi che l'agent sulla TV dà a root e al resolver DNS, nella lingua della TV (come Strings.kt dell'app)
SYSTEM_LABELS = {
    "it": ("Sistema TV (root)", "Resolver DNS di sistema"), "en": ("TV system (root)", "System DNS resolver"),
    "de": ("Fernsehersystem (root)", "System-DNS-Resolver"), "fr": ("Système de la TV (root)", "Résolveur DNS du système"),
    "es": ("Sistema de la TV (root)", "Resolutor DNS del sistema"), "nl": ("Tv-systeem (root)", "DNS-resolver van het systeem"),
    "pl": ("System telewizora (root)", "Systemowy resolver DNS"), "el": ("Σύστημα τηλεόρασης (root)", "Επιλυτής DNS συστήματος"),
    "sq": ("Sistemi i televizorit (root)", "Zgjidhësi DNS i sistemit"),
}


def localize_apps(lang: str) -> None:
    APPS["root"], APPS["android.dns"] = SYSTEM_LABELS.get(lang, SYSTEM_LABELS["en"])
# host, ip, app, porta, traffico (byte/s in entrata)
DESTS = [
    ("nrdp.prod.cloud.netflix.com", "54.73.239.34", "com.netflix.ninja", 443, 20_000),
    ("ipv4-c001-mil001-ix.1.oca.nflxvideo.net", "45.57.90.1", "com.netflix.ninja", 443, 1_500_000),
    ("ichnaea.netflix.com", "52.18.71.100", "com.netflix.ninja", 443, 3_000),
    ("www.youtube.com", "142.250.180.14", "com.google.android.youtube.tv", 443, 40_000),
    ("rr3---sn-hpa7zns7.googlevideo.com", "173.194.10.8", "com.google.android.youtube.tv", 443, 900_000),
    ("youtubei.googleapis.com", "142.250.184.10", "com.google.android.youtube.tv", 443, 15_000),
    ("atv-ps-eu.amazon.com", "52.95.115.9", "com.amazon.amazonvideo.livingroom", 443, 10_000),
    ("d25xi40x97liuc.cloudfront.net", "13.32.99.12", "com.amazon.amazonvideo.livingroom", 443, 600_000),
    ("disney.api.edge.bamgrid.com", "34.120.195.249", "com.disney.disneyplus", 443, 12_000),
    ("www.raiplay.it", "104.85.9.142", "root", 443, 30_000),
    ("atomatic.rai.it", "104.85.9.143", "root", 443, 8_000),
    ("analyticsehnwe.servicebus.windows.net", "20.86.89.92", "root", 443, 1_000),
    ("clients3.google.com", "142.250.180.3", "com.google.android.apps.mediashell", 443, 2_000),
    ("mtalk.google.com", "64.233.166.188", "com.google.android.gms|com.google.android.gsf", 5228, 500),
    ("dns.google", "8.8.4.4", "android.dns", 853, 300),
    ("t.appsflyer.com", "52.56.10.5", "com.disney.disneyplus", 443, 800),
    ("log.tiktokv.com", "161.117.70.145", "root", 443, 700),
    ("tracker.adnet.cn", "47.246.23.10", "root", 8080, 300),
]
TRUSTED = ("nrdp.prod.cloud.netflix.com", "www.youtube.com", "youtubei.googleapis.com", "www.raiplay.it",
           "clients3.google.com", "mtalk.google.com")


class FakeStream(threading.Thread):
    """Al posto di StreamClient: stessi eventi dell'agent sulla TV, dati inventati, niente rete."""

    def __init__(self, host, port, on_event, on_status, adb=None, remote_port=8888, watchdog=0, restart_capture=False):
        super().__init__(daemon=True, name="FakeStream")
        self.on_event, self.on_status = on_event, on_status
        self.connected = False
        self.vpn_on = True
        self.instance = uuid.uuid4().hex[:8]
        self.agent_stopped = threading.Event()
        self._stop = threading.Event()
        self._seq = 0
        self._id = 0
        self.live: dict[int, list] = {}

    def stop(self):
        self._stop.set()

    def emit(self, ev):
        self._seq += 1
        ev["seq"] = self._seq
        self.on_event(ev)

    def conn(self, host, ip, app, port, rate, ts=None):
        self._id += 1
        now = ts or time.time()
        self.emit({"ev": "conn", "id": self._id, "ts": int(now), "ts_ms": int(now * 1000), "app": app,
                   "app_label": APPS.get(app, app), "uid": 10000 + abs(hash(app)) % 500, "proto": "TCP", "ipver": 4,
                   "src_ip": "10.215.173.1", "src_port": random.randint(40000, 60000), "dst_ip": ip, "dst_port": port,
                   "host": host, "host_src": "sni" if host else None})
        self.live[self._id] = [random.randint(400, 2000), random.randint(1000, 9000), rate, max(100, rate // 15)]

    def run(self):
        self.connected = True
        self.emit({"ev": "hello", "agent": "tvsnex", "instance": self.instance, "vpn": True, "replay": 0})
        self.emit({"ev": "status", "vpn": True, "ipv6": False, "dns_upstream": "8.8.4.4", "sdk": 31, "device": TV_MODEL})
        self.on_status("collegato (eventi recuperati: 0)", "ok")
        for host, ip, app, _p, _r in DESTS:
            self.emit({"ev": "dns", "ts": int(time.time()), "app": app, "app_label": APPS.get(app, app), "uid": 0,
                       "qname": host, "qtype": "A", "rcode": 0, "answers": [ip], "cnames": [], "server": "8.8.4.4",
                       "rtt_ms": random.randint(8, 40), "ttl": 300})
        now = time.time()
        for k in range(6, 0, -1):          # una connessione periodica sospetta (beacon)
            self.conn("tracker.adnet.cn", "47.246.23.10", "root", 8080, 300, ts=now - k * 30.0)
        i = 0
        last_bytes = time.time()
        while not self._stop.is_set():
            host, ip, app, port, rate = DESTS[i % len(DESTS)] if i < len(DESTS) * 2 else random.choice(DESTS)
            if host != "tracker.adnet.cn":
                self.conn(host, ip, app, port, rate)
            if len(self.live) > 40:
                fid = next(iter(self.live))
                out, inb, *_ = self.live.pop(fid)
                self.emit({"ev": "close", "id": fid, "ts": int(time.time()), "bytes_out": out, "bytes_in": inb})
            if time.time() - last_bytes >= 1:
                last_bytes = time.time()
                flows = []
                for fid, v in self.live.items():
                    v[0] += int(v[3] * random.uniform(0.3, 1.2))
                    v[1] += int(v[2] * random.uniform(0.3, 1.2))
                    flows.append([fid, v[0], v[1]])
                self.emit({"ev": "bytes", "ts": int(time.time()), "flows": flows})
            i += 1
            self._stop.wait(0.35)
        self.connected = False

    def is_alive(self):            # noqa: D401 - come threading.Thread
        return super().is_alive()


class FakeAdb:
    """Basta perché la GUI creda di avere una TV collegata via Wi-Fi; nessun comando parte davvero."""
    path = "adb"
    serial = TV_SERIAL

    def __getattr__(self, name):
        def nothing(*a, **k):
            return False if name in ("is_online", "is_installed") else ""
        return nothing


# ============================================================================ un processo per lingua
ONLY = {x.strip() for x in os.environ.get("TVSNEX_MANUAL_ONLY", "").split(",") if x.strip()}


def one_language(lang: str, data_dir: str | None, keep: bool = False) -> None:
    import tkinter as tk
    import customtkinter as ctk
    work = Path(tempfile.mkdtemp(prefix=f"tvsnex-manual-{lang}-"))
    localize_apps(lang)
    out = OUT / lang
    out.mkdir(parents=True, exist_ok=True)
    home_dir = os.path.expanduser("~")

    # --- niente browser, niente file aperti con il programma predefinito
    import webbrowser
    webbrowser.open = webbrowser.open_new = webbrowser.open_new_tab = lambda *a, **k: True
    os.startfile = lambda *a, **k: None

    # --- tutte le finestre invisibili, senza fuoco né grab (il desktop di chi lavora non viene toccato)
    tk.Misc.focus_force = lambda self: None
    tk.Misc.focus_set = lambda self: None
    tk.Misc.grab_set = lambda self: None
    orig_tl = tk.Toplevel.__init__

    def tl_init(self, *a, **kw):
        orig_tl(self, *a, **kw)
        make_invisible(self)
        self.after(1, lambda: make_invisible(self) if self.winfo_exists() else None)
    tk.Toplevel.__init__ = tl_init
    orig_root = ctk.CTk.__init__

    def root_init(self, *a, **kw):
        orig_root(self, *a, **kw)
        make_invisible(self)
    ctk.CTk.__init__ = root_init
    orig_deic = tk.Wm.wm_deiconify

    def deic(self):
        orig_deic(self)
        make_invisible(self)
    tk.Wm.wm_deiconify = tk.Wm.deiconify = deic

    # --- programma con dati inventati
    sys.path.insert(0, str(ROOT))
    from tvsnex import ipinfo, pcloc
    from tvsnex.gui import app as appmod
    from tvsnex.i18n import set_language, tr
    from tvsnex.resolve import ReverseDns

    appmod.CONFIG_FILE = str(work / "config.json")
    appmod.TRUST_FILE = str(work / "trusted.json")
    appmod.SESSIONS_DIR = str(work / "sessions")
    if data_dir:
        appmod.DATA_DIR = data_dir
    appmod.StreamClient = FakeStream
    pcloc.locate = lambda timeout=30: pcloc.Fix(45.4642, 9.1900, 25.0)
    ipinfo.ptr = lambda ip, timeout=4: "server-" + ip.replace(".", "-") + ".example.net"
    ipinfo.rdap = lambda ip, timeout=15: {"name": "EXAMPLE-NET", "handle": "NET-DEMO-1", "type": "ALLOCATED PA",
                                          "start": ip.rsplit(".", 1)[0] + ".0", "end": ip.rsplit(".", 1)[0] + ".255",
                                          "country": "US", "registrant": "Example Hosting Inc.",
                                          "abuse": "abuse@example.net", "remarks": [], "source": "rdap.org"}
    ipinfo.tls_cert = lambda ip, sni=None, port=443, timeout=6: {
        "subject": f"CN={sni or 'example.net'}", "issuer": "C=US, O=Let's Encrypt, CN=R11", "cn": sni or "example.net",
        "issuer_org": "Let's Encrypt", "not_before": "Oct  1 00:00:00 2026 GMT", "not_after": "Dec 30 23:59:59 2026 GMT",
        "san": [sni or "example.net"], "serial": "04A1B2C3D4", "expired": False}

    class NoRdns(ReverseDns):
        def get(self, ip):
            return None
    appmod.ReverseDns = NoRdns

    # la "demo" della GUI, ma con l'aspetto di una TV collegata via Wi-Fi
    def connect_demo(self):
        host, _, port = self.demo.partition(":")
        self.port = int(port or 8899)
        label = f"{TV_MODEL}  ·  {TV_SERIAL}"
        self.device_menu.configure(values=[label])
        self.device_menu.set(label)
        self.info_label.configure(text=f"{TV_MODEL}  {TV_SERIAL}  ·  Android API 31")
        self.device_info = {"serial": TV_SERIAL, "model": TV_MODEL, "brand": "", "android": "12", "sdk": 31,
                            "android_id": "a1b2c3d4e5f60718"}
        self._ensure_stream(host)
    appmod.App._connect_demo = connect_demo
    orig_refresh = appmod.App._refresh

    def refresh(self, force=False):
        orig_refresh(self, force)
        if self.client is not None:
            self._status("ADB", tr("pronto"), appmod.theme.OK)
            self._status("DEVICE", "Android TV · API 31", appmod.theme.OK)
            self._status("AGENT", tr("installato"), appmod.theme.OK)
            self.mode_label.configure(text=tr("VPN LOCALE") + f"  ·  WI-FI  ·  WATCHDOG {appmod.WATCHDOG_SEC}s")
    appmod.App._refresh = refresh

    json.dump({"language": "", "terms_accepted": "", "home_lat": 45.4642, "home_lon": 9.19, "home_name": "Milano",
               "home_country": "IT", "tv_host": "192.168.1.50", "tv_port": 5555}, open(work / "config.json", "w"))
    json.dump({"trusted": list(TRUSTED)}, open(work / "trusted.json", "w"))

    if os.environ.get("TVSNEX_MANUAL_DEBUG"):
        orig_stop = appmod.App._stop

        def dbg_stop(self):
            import traceback
            print("STOP", time.strftime("%H:%M:%S"), flush=True)
            traceback.print_stack(limit=6)
            orig_stop(self)
        appmod.App._stop = dbg_stop
    app = appmod.App(demo="127.0.0.1:8899", out_dir=str(work / "captures"))
    app.geometry(f"{W}x{H}+0+0")
    shots: list[str] = []

    def scrub(root):
        """Nelle immagini niente percorsi con il nome utente vero."""
        stack = [root]
        while stack:
            w = stack.pop()
            try:
                t = w.cget("text")
                if isinstance(t, str) and home_dir in t:
                    w.configure(text=t.replace(home_dir, r"C:\Users\demo"))
            except (tk.TclError, ValueError, AttributeError):
                pass
            stack.extend(w.winfo_children())

    def rel(win, widget, where="c"):
        widget.update_idletasks()
        r = wintypes.RECT()
        u32.GetWindowRect(_hwnd(win), ctypes.byref(r))
        x0, y0 = widget.winfo_rootx() - r.left, widget.winfo_rooty() - r.top
        w, h = widget.winfo_width(), widget.winfo_height()
        return {"c": (x0 + w / 2, y0 + h / 2), "l": (x0 + 4, y0 + h / 2), "r": (x0 + w - 4, y0 + h / 2),
                "t": (x0 + w / 2, y0 + 4), "b": (x0 + w / 2, y0 + h - 4), "tl": (x0 + 10, y0 + 10)}[where]

    def shoot(name, win=None, marks=()):
        win = win or app
        scrub(win)
        img, _o = capture(win)
        pts = [(n, rel(win, wd, where) if not isinstance(wd, tuple) else wd, off)
               for n, wd, where, off in marks if wd is not None]
        if not ONLY or name in ONLY:
            save_png(annotate(img, pts), out / f"{name}.png")
        shots.append(name)

    def find(root, cls=None, text=None):
        stack = [root]
        while stack:
            w = stack.pop(0)
            ok = cls is None or isinstance(w, cls)
            if ok and text is not None:
                try:
                    ok = text in str(w.cget("text"))
                except (tk.TclError, ValueError, AttributeError):
                    ok = False
            if ok and w is not root:
                return w
            stack.extend(w.winfo_children())
        return None

    def tree_cell(win, tree, row=0, col="#1"):
        items = tree.get_children()
        if not items:
            return rel(win, tree)
        bb = tree.bbox(items[min(row, len(items) - 1)], col)
        r = wintypes.RECT()
        u32.GetWindowRect(_hwnd(win), ctypes.byref(r))
        if not bb:
            return rel(win, tree)
        return (tree.winfo_rootx() - r.left + bb[0] + bb[2] / 2, tree.winfo_rooty() - r.top + bb[1] + bb[3] / 2)

    def welcome_win():
        from tvsnex.gui.welcome import WelcomeWindow
        return next((w for w in app.winfo_children() if isinstance(w, WelcomeWindow)), None)

    def config_scroll(frac):
        page = app.pages["config"]
        page._parent_canvas.yview_moveto(frac)
        app.update()

    def scroll_to(widget):
        """Porta il riquadro di Config che contiene `widget` in cima alla vista."""
        page = app.pages["config"]
        canvas = page._parent_canvas
        app.update()
        top = widget.winfo_rooty() - page.winfo_rooty()
        total = max(page.winfo_height(), 1)
        canvas.yview_moveto(max(0.0, (top - 20) / total))
        app.update()

    steps = []

    def step(delay):
        def deco(fn):
            steps.append((delay, fn))
            return fn
        return deco

    # ------------------------------------------------------------------ lingua e termini
    @step(1500)
    def s_language():
        w = welcome_win()
        btn = find(w, ctk.CTkButton, "Italiano") or find(w, ctk.CTkButton)
        shoot("01-language", w, [(1, btn, "c", (-60, -50))])
        w._pick_language(lang)
        set_language(lang)

    @step(900)
    def s_terms():
        w = welcome_win()
        shoot("02-terms", w, [(1, w.text, "c", (-200, -80)), (2, w.btn_ok, "c", (-20, -50))])
        w._accept_ready = True
        w._accept()

    # ------------------------------------------------------------------ due sessioni salvate, poi il monitor
    @step(2500)
    def s_start1():
        app.geometry(f"{W}x{H}+0+0")
        if not app.monitoring:              # in modalità demo la GUI si collega già da sola all'avvio
            app._toggle_monitor()

    @step(5000)
    def s_stop1():
        if app.monitoring:
            app._toggle_monitor()

    @step(1500)
    def s_start2():
        if not app.monitoring:
            app._toggle_monitor()

    @step(22000)
    def s_main():
        app._show_tab("untrusted")
        app.update()
        side_export = find(app, ctk.CTkButton, "CSV")
        shoot("03-main", app, [
            (1, app.device_menu, "c", (0, 45)), (2, app.btn_start, "r", (40, -2)), (3, app.btn_screen, "r", (40, 0)),
            (4, side_export, "r", (40, 0)), (5, app.btn_manual, "r", (40, 0)), (6, app.sw_dns, "r", (60, 0)),
            (7, app.status_rows["ADB"][0].master, "r", (40, 0)), (8, app.c_conn, "r", (30, 0)),
            (9, app.tabbar, "b", (0, 30)), (10, app.search, "b", (0, 30)), (11, app.det_card, "t", (0, 40)),
            (12, app.log_card, "t", (0, 40))])

    @step(500)
    def s_untrusted():
        t = app.lists["untrusted"]["tree"]
        shoot("04-untrusted", app, [(1, tree_cell(app, t, 0, "#1"), None, (30, 40)),
                                    (2, tree_cell(app, t, 1, "#2"), None, (0, 45)),
                                    (3, tree_cell(app, t, 2, "#5"), None, (0, 45)),
                                    (4, tree_cell(app, t, 3, "#11"), None, (-20, 45))])

    @step(500)
    def s_trusted():
        app._show_tab("trusted")
        app.update()
        t = app.lists["trusted"]["tree"]
        untrust_all = find(app.pages["trusted"], ctk.CTkButton, tr("✕ Untrust tutti"))
        shoot("05-trusted", app, [(1, tree_cell(app, t, 0, "#1"), None, (30, 40)), (2, untrust_all, "c", (0, 40))])

    @step(500)
    def s_ipdetail():
        app._show_tab("untrusted")
        t = app.lists["untrusted"]["tree"]
        items = t.get_children()
        if items:
            t.selection_set(items[0])
            app._on_select("untrusted")
        app._open_ip_detail()

    @step(3500)
    def s_ipdetail_shot():
        w = app.ipdetail_win
        if w is not None:
            save = find(w, ctk.CTkButton, tr("Salva"))
            shoot("06-ip-detail", w, [(1, w.text, "c", (-180, -120)), (2, save, "c", (0, -45))])
            app._close_ip_detail()

    @step(800)
    def s_map():
        app._show_tab("map")
        app.map.fit_world()

    @step(4000)
    def s_map_shot():
        m = app.map
        tools = m.detach_btn.master
        btns = [b for b in tools.winfo_children() if isinstance(b, ctk.CTkButton)]
        locate = next((b for b in btns if b.cget("text") == "⌖"), btns[0])
        shoot("07-map", app, [(1, m.legend, "r", (40, 0)), (2, btns[1], "l", (-60, 28)), (3, locate, "l", (-40, 0)),
                              (4, m.heat_btn, "l", (-40, 0)), (5, app.trust_seg, "l", (-40, 0)),
                              (6, app.btn_new, "l", (-40, 0)), (7, app.apps_list, "l", (-40, 0))])

    @step(800)
    def s_graph():
        app._show_tab("graph")

    @step(6000)
    def s_graph_shot():
        g = app.graph
        hier = find(g, ctk.CTkButton, tr("Gerarchico"))
        shoot("08-graph", app, [(1, g.legend, "r", (40, 0)), (2, hier, "t", (0, -40))])

    @step(500)
    def s_timeline():
        app._show_tab("timeline")

    @step(2500)
    def s_timeline_shot():
        shoot("09-timeline", app, [])

    @step(500)
    def s_dns():
        app._show_tab("dns")

    @step(1500)
    def s_dns_shot():
        t = app.dns_table.tree
        shoot("10-dns", app, [(1, tree_cell(app, t, 0, "#2"), None, (0, 45)), (2, tree_cell(app, t, 0, "#3"), None, (40, 45)),
                              (3, tree_cell(app, t, 0, "#6"), None, (0, 45))])

    @step(500)
    def s_alerts():
        app._show_tab("alerts")

    @step(1500)
    def s_alerts_shot():
        t = app.alert_table.tree
        clear = find(app.pages["alerts"], ctk.CTkButton, tr("Svuota"))
        shoot("11-alerts", app, [(1, tree_cell(app, t, 0, "#3"), None, (0, 45)), (2, tree_cell(app, t, 0, "#8"), None, (0, 45)),
                                 (3, clear, "c", (0, 40))])

    @step(800)
    def s_sessions():
        app._show_tab("sessions")

    @step(1500)
    def s_sessions_shot():
        page = app.pages["sessions"]
        from tkinter import ttk
        tree = find(page, ttk.Treeview)
        first = None
        for iid in tree.get_children():
            kids = tree.get_children(iid)
            if kids:
                first = kids[0]
                tree.see(first)
                tree.selection_set(first)
                break
        app.update()
        bb = tree.bbox(first, "#0") if first else None
        r = wintypes.RECT()
        u32.GetWindowRect(_hwnd(app), ctypes.byref(r))
        row = ((tree.winfo_rootx() - r.left + bb[0] + 120, tree.winfo_rooty() - r.top + bb[1] + bb[3] / 2)
               if bb else rel(app, tree))
        shoot("12-sessions", app, [(1, row, None, (160, 60)),
                                   (2, find(page, ctk.CTkButton, tr("Confronta")), "t", (0, -40)),
                                   (3, find(page, ctk.CTkButton, tr("Rivedi")), "t", (0, -40)),
                                   (4, find(page, ctk.CTkButton, tr("Report")), "t", (0, -40))])

    @step(500)
    def s_config():
        app._show_tab("config")

    @step(2500)
    def s_config_wifi():
        config_scroll(0.0)
        page = app.pages["config"]
        shoot("13-config-wifi", app, [
            (1, app.e_tv_host, "c", (0, -40)), (2, app.e_tv_port, "r", (40, 0)),
            (3, find(page, ctk.CTkButton, tr("Connetti")), "l", (-40, 0)),
            (4, find(page, ctk.CTkButton, tr("Disconnetti")), "t", (0, -28)),
            (5, find(page, ctk.CTkButton, tr("Da USB a Wi-Fi")), "r", (40, 0)),
            (6, find(page, ctk.CTkButton, tr("Accoppia")), "r", (40, 0)),
            (7, app.sw_tv_auto, "b", (0, 40))])

    @step(800)
    def s_config_pos():
        page = app.pages["config"]
        win_btn = find(page, ctk.CTkButton, tr("Da Windows (Wi-Fi/GPS)"))
        scroll_to(app.e_lat)
        shoot("14-config-position", app, [
            (1, win_btn, "t", (0, -40)), (2, app.e_lat, "c", (60, -30)),
            (3, find(page, ctk.CTkButton, tr("Scegli file .mmdb…")), "t", (0, -40)),
            (4, find(page, ctk.CTkButton, tr("Scarica mappa")), "b", (0, 40)),
            (5, app.sw_dark, "t", (0, -40))])

    @step(800)
    def s_config_agent():
        page = app.pages["config"]
        scroll_to(app.e_apk)
        shoot("15-config-agent", app, [
            (1, app.e_apk, "c", (0, -40)),
            (2, find(page, ctk.CTkButton, tr("Installa ora")), "b", (0, 40)),
            (3, find(page, ctk.CTkButton, tr("Disinstalla dalla TV")), "b", (0, 40)),
            (4, app.lang_menu, "t", (0, -40))])

    @step(500)
    def s_about():
        from tvsnex.gui import about
        about.show(app, app.fonts)

    @step(2000)
    def s_about_shot():
        from customtkinter import CTkToplevel
        w = [x for x in app.winfo_children() if isinstance(x, CTkToplevel)][-1]
        shoot("16-about", w, [])
        w.destroy()

    @step(500)
    def s_end():
        print(f"[{lang}] {len(shots)} immagini in {out}", flush=True)
        try:
            app._toggle_monitor()
        except Exception:  # noqa: BLE001
            pass
        app.adb = FakeAdb()
        app._on_close()

    def run(i=0):
        if i >= len(steps):
            return
        if ONLY and ONLY <= set(shots) and i < len(steps) - 1:
            i = len(steps) - 1
        delay, fn = steps[i]

        def go():
            if os.environ.get("TVSNEX_MANUAL_DEBUG"):
                print("STEP", fn.__name__, time.strftime("%H:%M:%S"), flush=True)
            try:
                fn()
            except Exception:  # noqa: BLE001 - una scena rotta non deve fermare le altre
                import traceback
                traceback.print_exc()
            run(i + 1)
        app.after(delay, go)

    run()
    app.mainloop()
    if not keep:
        shutil.rmtree(work, ignore_errors=True)


def main() -> int:
    ap = argparse.ArgumentParser(description="Screenshot del manuale di TVSnex (invisibili, dati inventati)")
    ap.add_argument("--lang", default=",".join(LANGS))
    ap.add_argument("--one", help=argparse.SUPPRESS)
    ap.add_argument("--keep", action="store_true", help="non cancellare la cartella di lavoro temporanea")
    ap.add_argument("--only", default="", help="solo questi screenshot, per esempio 03-main (gli altri restano)")
    ap.add_argument("--data", default="", help="cartella con dbip-city-lite.mmdb, dbip-asn-lite.mmdb e vector-10m.json.gz")
    a = ap.parse_args()
    if a.only:
        os.environ["TVSNEX_MANUAL_ONLY"] = a.only
    if os.name != "nt":
        sys.exit("make_manual.py: serve Windows (PrintWindow)")
    if a.one:
        one_language(a.one, a.data or None, a.keep)
        return 0
    for lang in [x.strip() for x in a.lang.split(",") if x.strip()]:
        cmd = [sys.executable, __file__, "--one", lang] + (["--keep"] if a.keep else []) + (["--data", a.data] if a.data else [])
        r = subprocess.run(cmd, cwd=ROOT)
        if r.returncode:
            print(f"[{lang}] errore {r.returncode}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
