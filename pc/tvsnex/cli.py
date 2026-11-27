"""Riga di comando di TVSnex.

    python pc/tvsnex.py devices                 TV collegate ad adb
    python pc/tvsnex.py connect 192.168.1.50    collega una TV con debug di rete
    python pc/tvsnex.py build                   compila l'APK (Gradle)
    python pc/tvsnex.py install                 installa l'APK e concede VPN/overlay/notifiche
    python pc/tvsnex.py start                   avvia il monitoraggio e lo ascolta dal PC (= watch)
    python pc/tvsnex.py watch                   ascolta un monitoraggio già avviato
    python pc/tvsnex.py stop                    ferma il monitoraggio
    python pc/tvsnex.py pull                    scarica i registri salvati sulla TV
    python pc/tvsnex.py logcat                  log di Android dell'app (tag TVSnex)
    python pc/tvsnex.py status                  stato della TV e dell'app

La disinstallazione si fa a mano:  adb uninstall com.tvsnex.agent
"""
from __future__ import annotations

import argparse
import csv
import socket
import datetime as dt
import glob
import json
import os
import shutil
import subprocess
import sys
import threading
import time

from . import AGENT_PORT, LOG_DIR, PACKAGE, __version__
from .adb import Adb, AdbError, find_adb
from .cli_stream import StreamClient
from .paths import BUNDLE_DIR, HOME_DIR

PC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))      # .../TVSnex/pc
ROOT = os.path.dirname(PC_DIR)                                             # .../TVSnex
ANDROID_DIR = os.path.join(ROOT, "android")
APK_BUILT = os.path.join(ANDROID_DIR, "app", "build", "outputs", "apk", "debug", "app-debug.apk")
APK_DEFAULT = os.path.join(ROOT, "TVSnex.apk")
CAPTURES = os.path.join(PC_DIR, "captures")
HERE = HOME_DIR                     # cartella di lavoro della GUI: pc/ da sorgente, accanto all'exe se impacchettato


def find_apk(explicit: str | None) -> str | None:
    """APK dell'agent: quello indicato, altrimenti TVSnex.apk accanto al programma o nella radice del progetto."""
    if explicit:
        return explicit if os.path.isfile(explicit) else None
    candidates = [os.path.join(HERE, "TVSnex.apk"), os.path.join(BUNDLE_DIR, "TVSnex.apk"), APK_DEFAULT, APK_BUILT]
    return next((c for c in candidates if os.path.isfile(c)), None)


def probe_agent(port: int, timeout: float = 3.0) -> dict | None:
    """Prova a leggere l'evento 'hello' dall'agent attraverso il forward."""
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=timeout) as s:
            s.settimeout(timeout)
            s.sendall(b'{"cmd":"since","seq":999999999}\n')     # niente replay: ci basta l'hello
            data = b""
            while b"\n" not in data:
                chunk = s.recv(4096)
                if not chunk:
                    return None
                data += chunk
            return json.loads(data.split(b"\n", 1)[0])
    except (OSError, ValueError):
        return None

USE_COLOR = sys.stdout.isatty() and os.name != "nt" or os.environ.get("WT_SESSION") is not None
COLORS = {"ok": "\033[32m", "err": "\033[31m", "dim": "\033[90m", "warn": "\033[33m", "": ""}


def say(msg: str, kind: str = "") -> None:
    if USE_COLOR and COLORS.get(kind):
        msg = COLORS[kind] + msg + "\033[0m"
    print(msg, flush=True)


def _adb(a) -> Adb:
    return Adb(a.serial, a.adb)


def _device(a) -> Adb:
    adb = _adb(a)
    d = adb.select_device()
    say(f"TV: {d.serial}  {adb.describe()}", "dim")
    return adb


# --------------------------------------------------------------------------- comandi semplici
def cmd_devices(a) -> int:
    adb = _adb(a)
    say(f"adb: {adb.path}", "dim")
    devs = adb.devices()
    if not devs:
        say("nessun dispositivo. Sulla TV: Impostazioni > Preferenze dispositivo > Info > premi 7 volte 'Build', "
            "poi Opzioni sviluppatore > Debug USB (e/o Debug di rete). Poi: tvsnex.py connect <ip-della-tv>", "warn")
    for d in devs:
        say(f"{d.serial:28} {d.state:14} {d.model}")
    return 0


def cmd_connect(a) -> int:
    try:
        out = _adb(a).connect(a.address)
    except AdbError as e:
        say(str(e), "err")
        return 1
    say(out, "ok")
    say("Se è il primo collegamento, conferma sulla TV la richiesta 'Consentire il debug?'", "dim")
    return 0


def _java_home() -> str | None:
    """JDK per Gradle 8.14 / Kotlin 2.0: serve Java 17 o 21 (Java 25 non è supportato)."""
    def version_ok(path: str) -> bool:
        name = os.path.basename(path.rstrip("\\/")).lower()
        return any(v in name for v in ("17", "21"))
    env = os.environ.get("JAVA_HOME")
    if env and os.path.isdir(env):
        return env
    home = os.path.expanduser("~")
    cands = sorted(glob.glob(os.path.join(home, ".jdks", "*")), reverse=True)
    cands = [c for c in cands if version_ok(c)] + [c for c in cands if not version_ok(c)]
    cands += [r"C:\Program Files\Android\Android Studio\jbr", "/Applications/Android Studio.app/Contents/jbr/Contents/Home"]
    for c in cands:
        if os.path.isfile(os.path.join(c, "bin", "java.exe" if os.name == "nt" else "java")):
            return c
    return None


def cmd_build(a) -> int:
    gradlew = os.path.join(ANDROID_DIR, "gradlew.bat" if os.name == "nt" else "gradlew")
    env = dict(os.environ)
    jh = _java_home()
    if jh:
        env["JAVA_HOME"] = jh
        say(f"JAVA_HOME = {jh}", "dim")
    tasks = ["assembleDebug"] + ([] if a.skip_tests else ["testDebugUnitTest"])
    say("compilazione: " + " ".join(tasks))
    rc = subprocess.call([gradlew, "--no-daemon", *tasks], cwd=ANDROID_DIR, env=env, shell=(os.name == "nt"))
    if rc != 0:
        say("compilazione fallita", "err")
        return rc
    shutil.copyfile(APK_BUILT, APK_DEFAULT)
    say(f"APK pronto: {APK_DEFAULT}", "ok")
    return 0


def _apk(a) -> str:
    p = find_apk(a.apk)
    if p:
        return p
    raise AdbError("APK non trovato: esegui prima `tvsnex.py build` oppure indica --apk <file>")


def cmd_install(a) -> int:
    adb = _device(a)
    apk = _apk(a)
    say(f"installazione di {apk} ...")
    say(adb.install(apk), "dim")
    for w in adb.grant_permissions():
        say("avviso: " + w, "warn")
    say("permessi: " + adb.appops(), "dim")
    say("installata. Avvio: tvsnex.py start", "ok")
    return 0


def cmd_stop(a) -> int:
    adb = _device(a)
    adb.stop_capture()
    adb.remove_forward(a.port)
    say("monitoraggio fermato (l'app resta installata)", "ok")
    return 0


def cmd_pull(a) -> int:
    adb = _device(a)
    dest = os.path.abspath(a.dest or os.path.join(PC_DIR, "logs", time.strftime("%Y%m%d-%H%M%S")))
    os.makedirs(dest, exist_ok=True)
    try:
        out = adb.run("pull", LOG_DIR + "/.", dest, timeout=300)
        say(out, "dim")
    except AdbError as e:
        # Ripiego (alcune versioni di Android non lasciano leggere Android/data ad adb):
        # l'APK di debug è "debuggable", quindi run-as può leggere i file dell'app.
        say(f"adb pull non riuscito ({e}); provo con run-as ...", "warn")
        names = adb.shell(f"run-as {PACKAGE} ls files/logs 2>/dev/null").split()
        if not names:
            names = adb.shell(f"run-as {PACKAGE} sh -c 'ls /sdcard/Android/data/{PACKAGE}/files/logs'").split()
        for n in names:
            data = subprocess.run([adb.path, "-s", adb.serial, "exec-out", "run-as", PACKAGE, "cat",
                                   f"{LOG_DIR}/{n}"], capture_output=True).stdout
            with open(os.path.join(dest, n), "wb") as f:
                f.write(data)
    files = sorted(os.listdir(dest))
    say(f"{len(files)} file in {dest}", "ok")
    for n in files:
        say(f"  {n}  ({os.path.getsize(os.path.join(dest, n)):,} byte)", "dim")
    return 0


def cmd_logcat(a) -> int:
    adb = _device(a)
    args = [adb.path, "-s", adb.serial, "logcat", "-v", "time", "TVSnex:V", "AndroidRuntime:E", "*:S"]
    if a.dump:
        args.insert(4, "-d")
    try:
        return subprocess.call(args)
    except KeyboardInterrupt:
        return 0


def cmd_status(a) -> int:
    adb = _device(a)
    inst = adb.is_installed()
    say(f"app installata: {'sì' if inst else 'no'}", "ok" if inst else "warn")
    if inst:
        say("permessi: " + adb.appops(), "dim")
        run = adb.service_running()
        say(f"monitoraggio: {'attivo' if run else 'fermo'}", "ok" if run else "dim")
        say("registri sulla TV:", "dim")
        say(adb.shell(f"ls -l {LOG_DIR} 2>&1") or "  (nessuno)", "dim")
    return 0


# --------------------------------------------------------------------------- watch
class Recorder:
    """Stampa gli eventi a schermo e li salva in pc/captures/ (JSONL + CSV come sulla TV)."""

    def __init__(self, show_dns: bool):
        os.makedirs(CAPTURES, exist_ok=True)
        stamp = time.strftime("%Y%m%d-%H%M%S")
        self.jsonl_path = os.path.join(CAPTURES, f"tvsnex-{stamp}.jsonl")
        self.csv_path = os.path.join(CAPTURES, f"tvsnex-{stamp}.csv")
        self.jsonl = open(self.jsonl_path, "a", encoding="utf-8")
        self.csv_file = open(self.csv_path, "a", encoding="utf-8", newline="")
        self.csv = csv.writer(self.csv_file)
        self.csv.writerow(["time", "app", "app_label", "proto", "domain", "ip", "port", "domain_source"])
        self.pending: dict[int, dict] = {}
        self.labels: dict[str, str] = {}
        self.show_dns = show_dns
        self.count = 0
        self.lock = threading.Lock()

    @staticmethod
    def _t(ts) -> str:
        try:
            return dt.datetime.fromtimestamp(float(ts)).strftime("%H:%M:%S")
        except (TypeError, ValueError):
            return "--:--:--"

    @staticmethod
    def _who(ev: dict) -> str:
        return ev.get("app_label") or ev.get("app") or "?"

    def _row(self, c: dict) -> None:
        ts = c.get("ts_ms", (c.get("ts") or 0) * 1000) / 1000
        self.csv.writerow([dt.datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S"), c.get("app", ""),
                           c.get("app_label", ""), c.get("proto", ""), c.get("host") or "", c.get("dst_ip", ""),
                           c.get("dst_port", ""), c.get("host_src") or ""])

    def event(self, ev: dict) -> None:
        with self.lock:
            self.jsonl.write(json.dumps(ev, ensure_ascii=False) + "\n")
            kind = ev.get("ev")
            if kind == "conn":
                if ev.get("app_label"):
                    self.labels[ev.get("app")] = ev["app_label"]
                if ev.get("dst_port") == 53:
                    return
                self.count += 1
                dest = ev.get("host") or ev.get("dst_ip")
                say(f"{self._t(ev.get('ts'))}  {ev.get('proto', ''):3}  {dest}:{ev.get('dst_port')}"
                    f"   {self._who(ev)}" + ("" if ev.get("host") else f"   ({ev.get('dst_ip')})"))
                if ev.get("host"):
                    self._row(ev)
                else:
                    self.pending[ev.get("id")] = ev
            elif kind == "update":
                c = self.pending.pop(ev.get("id"), None)
                if c is not None:
                    c["host"], c["host_src"] = ev.get("host"), ev.get("host_src")
                    self._row(c)
                    say(f"          -> {ev.get('host')}  ({c.get('dst_ip')}:{c.get('dst_port')}, {ev.get('host_src')})", "dim")
            elif kind == "close":
                c = self.pending.pop(ev.get("id"), None)
                if c is not None:
                    self._row(c)
            elif kind == "dns":
                answers = ev.get("answers") or []
                self.csv.writerow([dt.datetime.fromtimestamp(ev.get("ts", 0)).strftime("%Y-%m-%d %H:%M:%S"),
                                   ev.get("app", ""), ev.get("app_label") or self.labels.get(ev.get("app"), ""), "DNS", ev.get("qname", ""),
                                   answers[0] if answers else ev.get("server", ""), 53, ev.get("qtype", "")])
                if self.show_dns:
                    say(f"{self._t(ev.get('ts'))}  DNS  {ev.get('qname')} -> {', '.join(answers[:3]) or ev.get('rcode')}", "dim")
            elif kind == "status":
                if ev.get("vpn"):
                    say(f"monitoraggio attivo sulla TV ({ev.get('device', '')}, API {ev.get('sdk', '?')}, "
                        f"DNS {ev.get('dns_upstream', '?')})", "ok")
                else:
                    say("monitoraggio fermato sulla TV" + (f": {ev['reason']}" if ev.get("reason") else ""), "warn")

    def close(self) -> None:
        with self.lock:
            for c in self.pending.values():
                self._row(c)
            self.pending.clear()
            self.jsonl.close()
            self.csv_file.close()


def watch(adb: Adb, a) -> int:
    adb.forward(a.port, AGENT_PORT)
    rec = Recorder(a.dns)
    say(f"ascolto su 127.0.0.1:{a.port} (adb forward -> TV:{AGENT_PORT}). Ctrl+C per fermare.", "dim")
    say(f"salvataggio: {rec.csv_path}", "dim")
    client = StreamClient(a.port, rec.event, lambda m, k="": say(m, k), adb, AGENT_PORT, a.watchdog)
    client.start()
    stopped_by_user = False
    try:
        while client.is_alive():
            client.join(0.5)
    except KeyboardInterrupt:
        stopped_by_user = True
        say("\ninterruzione: fermo il monitoraggio sulla TV...", "warn")
    finally:
        client.stop()
        if stopped_by_user and not a.leave_running:
            try:
                adb.stop_capture()
            except AdbError as e:
                say(f"adb: {e}", "err")
        adb.remove_forward(a.port)
        rec.close()
        say(f"{rec.count} connessioni. File: {rec.csv_path}", "ok")
    return 0


def cmd_watch(a) -> int:
    adb = _device(a)
    if not adb.service_running():
        say("il monitoraggio non è attivo sulla TV: usa `tvsnex.py start`", "err")
        return 1
    return watch(adb, a)


def cmd_start(a) -> int:
    adb = _device(a)
    if not adb.is_installed():
        say("TVSnex non è installata sulla TV: esegui `tvsnex.py install`", "err")
        return 1
    say(adb.start_capture(a.lang, a.delay, a.background), "dim")
    say(f"avviso a schermo sulla TV per {a.delay} s, poi parte il monitoraggio", "ok")
    if a.no_watch:
        say("modalità solo-file: senza un PC collegato il watchdog resta spento e il servizio "
            "non si ferma da solo. Fermalo con `tvsnex.py stop`; registri con `tvsnex.py pull`.", "warn")
        return 0
    # aspetta che il servizio sia partito
    deadline = time.time() + a.delay + 20
    while time.time() < deadline:
        if adb.service_running():
            break
        time.sleep(1)
    else:
        say("il servizio non è partito: guarda lo schermo della TV (consenso VPN?) o `tvsnex.py logcat -d`", "err")
        return 1
    return watch(adb, a)


# --------------------------------------------------------------------------- main
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="tvsnex", description="TVSnex: diagnostica di rete della TV Android via adb")
    p.add_argument("-s", "--serial", help="seriale adb della TV (se ne sono collegate più di una)")
    p.add_argument("--adb", help="percorso di adb (predefinito: Android SDK o PATH)")
    p.add_argument("--version", action="version", version=f"TVSnex {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("devices", help="elenca le TV collegate").set_defaults(fn=cmd_devices)
    c = sub.add_parser("connect", help="collega una TV con debug di rete (adb connect)")
    c.add_argument("address", help="IP della TV, es. 192.168.1.50 o 192.168.1.50:5555")
    c.set_defaults(fn=cmd_connect)
    b = sub.add_parser("build", help="compila l'APK con Gradle")
    b.add_argument("--skip-tests", action="store_true")
    b.set_defaults(fn=cmd_build)
    i = sub.add_parser("install", help="installa l'APK e concede i permessi")
    i.add_argument("--apk", help=f"APK da installare (predefinito: {APK_DEFAULT})")
    i.set_defaults(fn=cmd_install)

    def watch_opts(x):
        x.add_argument("--port", type=int, default=AGENT_PORT, help="porta locale sul PC (predefinita 8888)")
        x.add_argument("--watchdog", type=int, default=30,
                       help="secondi senza PC dopo i quali la TV ferma il monitoraggio (0 = spento; predefinito 30)")
        x.add_argument("--dns", action="store_true", help="mostra anche le query DNS")
        x.add_argument("--leave-running", action="store_true",
                       help="con Ctrl+C non fermare subito la TV (si fermerà comunque col watchdog)")

    st = sub.add_parser("start", help="avvia il monitoraggio e lo ascolta")
    st.add_argument("--delay", type=int, default=5, help="secondi di avviso a schermo prima dell'avvio (predefinito 5)")
    st.add_argument("--foreground", dest="background", action="store_false",
                    help="dopo l'avvio lascia l'app TVSnex aperta sulla TV (di norma si riduce e resta solo l'icona VPN)")
    st.add_argument("--lang", choices=["it", "en", "de", "fr", "es", "nl", "pl", "el", "sq"], help="lingua dell'app sulla TV")
    st.add_argument("--no-watch", action="store_true", help="non ascoltare dal PC (solo registro su file)")
    watch_opts(st)
    st.set_defaults(fn=cmd_start)
    w = sub.add_parser("watch", help="ascolta un monitoraggio già avviato")
    watch_opts(w)
    w.set_defaults(fn=cmd_watch)
    sp = sub.add_parser("stop", help="ferma il monitoraggio")
    sp.add_argument("--port", type=int, default=AGENT_PORT)
    sp.set_defaults(fn=cmd_stop)
    pl = sub.add_parser("pull", help="scarica i registri dalla TV")
    pl.add_argument("--dest", help="cartella di destinazione (predefinita pc/logs/<data>)")
    pl.set_defaults(fn=cmd_pull)
    lc = sub.add_parser("logcat", help="log di Android dell'app")
    lc.add_argument("-d", "--dump", action="store_true", help="stampa ed esci invece di seguire")
    lc.set_defaults(fn=cmd_logcat)
    sub.add_parser("status", help="stato di TV e app").set_defaults(fn=cmd_status)
    return p


def main(argv=None) -> int:
    try:
        sys.stdout.reconfigure(errors="replace")   # console Windows senza UTF-8
    except AttributeError:
        pass
    a = build_parser().parse_args(argv)
    try:
        return a.fn(a)
    except AdbError as e:
        say(f"errore: {e}", "err")
        return 2
    except KeyboardInterrupt:
        return 130
