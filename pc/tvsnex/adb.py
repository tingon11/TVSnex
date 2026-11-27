"""Wrapper minimale attorno al comando `adb` (via subprocess, nessuna libreria esterna).

Ripreso da DroidSnex e adattato alla TV: collegamento via Wi-Fi (adb connect / pair / tcpip),
permesso overlay, avvio con avviso a tempo, e nessuna disinstallazione automatica.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import time
from dataclasses import dataclass

from . import ACTION_START, ACTION_STOP, ACTIVITY, ADB_WIFI_PORT, PACKAGE
from . import platform_tools
from .i18n import tr
from .proc import hidden


def _parse_service_string(out: str) -> str:
    """Estrae la stringa UTF-16 dal dump di `service call` (le colonne fra apici: '1.2.3.4.5...')."""
    chunks = re.findall(r"'([^']*)'", out)
    text = "".join(chunks).replace(".", "").replace(" ", "")
    return text.strip()


class AdbError(RuntimeError):
    pass


@dataclass
class Device:
    serial: str
    state: str          # "device", "unauthorized", "offline", ...
    model: str = ""

    @property
    def wifi(self) -> bool:
        """True se il device è collegato via rete (seriale ip:porta o mDNS)."""
        return bool(re.fullmatch(r"[\d.]+:\d+|\[[0-9a-fA-F:]+\]:\d+", self.serial)) or "._adb-tls-" in self.serial


def sdk_adb() -> str | None:
    """adb dell'Android SDK o del PATH (quello che si usa di solito a mano)."""
    exe = "adb.exe" if os.name == "nt" else "adb"
    candidates = [os.environ.get("ADB")]
    for var in ("ANDROID_HOME", "ANDROID_SDK_ROOT"):
        if os.environ.get(var):
            candidates.append(os.path.join(os.environ[var], "platform-tools", exe))
    if os.name == "nt" and os.environ.get("LOCALAPPDATA"):
        candidates.append(os.path.join(os.environ["LOCALAPPDATA"], "Android", "Sdk", "platform-tools", exe))
    candidates.append(os.path.expanduser(os.path.join("~", "Library", "Android", "sdk", "platform-tools", exe)))
    candidates.append(os.path.expanduser(os.path.join("~", "Android", "Sdk", "platform-tools", exe)))
    for c in candidates:
        if c and os.path.isfile(c):
            return c
    return shutil.which("adb")


def find_adb(explicit: str | None = None) -> str | None:
    """Ordine: percorso esplicito, adb scaricato in pc/tools/platform-tools (tab Config),
    poi quello dell'Android SDK o del PATH."""
    if explicit:
        return explicit if os.path.isfile(explicit) else None
    return platform_tools.local_adb() or sdk_adb()


class Adb:
    def __init__(self, serial: str | None = None, adb_path: str | None = None):
        self.path = find_adb(adb_path)
        if not self.path:
            raise AdbError(tr(
                "adb non trovato: scaricalo dal tab Config (Android Platform Tools di Google, "
                "in pc/tools/platform-tools) oppure installa l'Android SDK."
            ))
        self.serial = serial

    # ------------------------------------------------------------------ base
    def run(self, *args: str, timeout: float = 30, check: bool = True, device: bool = True) -> str:
        cmd = [self.path]
        if device and self.serial:
            cmd += ["-s", self.serial]
        cmd += list(args)
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                               encoding="utf-8", errors="replace", **hidden())
        except subprocess.TimeoutExpired as e:
            raise AdbError(f"timeout: {' '.join(cmd)}") from e
        except OSError as e:
            raise AdbError(tr("impossibile eseguire adb: {e}", e=e)) from e
        out = (p.stdout or "") + (p.stderr or "")
        if check and p.returncode != 0:
            raise AdbError(f"{' '.join(args)} -> {out.strip()}")
        return out.strip()

    def shell(self, command: str, timeout: float = 30, check: bool = False) -> str:
        return self.run("shell", command, timeout=timeout, check=check)

    def screencap(self, path: str, timeout: float = 20) -> None:
        """Screenshot della TV (PNG) in `path`, via `adb exec-out screencap -p`."""
        cmd = [self.path] + (["-s", self.serial] if self.serial else []) + ["exec-out", "screencap", "-p"]
        try:
            p = subprocess.run(cmd, capture_output=True, timeout=timeout, **hidden())
        except subprocess.TimeoutExpired as e:
            raise AdbError(f"timeout: {' '.join(cmd)}") from e
        except OSError as e:
            raise AdbError(tr("impossibile eseguire adb: {e}", e=e)) from e
        if p.returncode != 0 or not p.stdout.startswith(b"\x89PNG"):
            raise AdbError("screencap -> " + (p.stderr or b"").decode("utf-8", "replace").strip()[:200])
        with open(path, "wb") as f:
            f.write(p.stdout)

    def version(self) -> str:
        return self.run("version", device=False).splitlines()[0]

    # ------------------------------------------------------------------ device
    def devices(self) -> list[Device]:
        out = self.run("devices", "-l", device=False)
        devs = []
        for line in out.splitlines()[1:]:
            parts = line.split()
            if len(parts) < 2 or line.startswith("*"):
                continue
            model = next((p.split(":", 1)[1] for p in parts[2:] if p.startswith("model:")), "")
            devs.append(Device(parts[0], parts[1], model))
        return devs

    def select_device(self) -> Device:
        """Sceglie il device da usare. Errore chiaro se assente o non autorizzato."""
        devs = self.devices()
        if self.serial:
            devs = [d for d in devs if d.serial == self.serial]
        ready = [d for d in devs if d.state == "device"]
        if not ready:
            if any(d.state == "unauthorized" for d in devs):
                raise AdbError(tr("TV non autorizzata: conferma sulla TV la richiesta 'Consentire il debug?' "
                                  "(spunta 'Consenti sempre da questo computer')."))
            if devs:
                raise AdbError(tr("Device in stato '{s}'. Ricollega il cavo o riavvia adb (adb kill-server).", s=devs[0].state))
            raise AdbError(tr("Nessuna TV collegata: collegala via Wi-Fi dal tab Config (debug di rete) o via USB."))
        if len(ready) > 1 and not self.serial:
            names = ", ".join(f"{d.serial} ({d.model})" for d in ready)
            raise AdbError(tr("Più device collegati: {names}. Scegline uno con --serial.", names=names))
        self.serial = ready[0].serial
        return ready[0]

    def is_online(self) -> bool:
        try:
            return any(d.serial == self.serial and d.state == "device" for d in self.devices())
        except AdbError:
            return False

    def wait_for_device(self, poll: float = 1.0, on_wait=None, stop_event=None) -> bool:
        """Attende che il device (ri)compaia (cavo o Wi-Fi). Per un device Wi-Fi riprova anche
        `adb connect`. False se `stop_event` viene impostato prima."""
        last_connect = 0.0
        while not self.is_online():
            if stop_event is not None and stop_event.is_set():
                return False
            if on_wait:
                on_wait()
            if self.serial and Device(self.serial, "").wifi and time.time() - last_connect > 5:
                last_connect = time.time()
                self.run("connect", self.serial, device=False, timeout=10, check=False)
            if stop_event is not None:
                stop_event.wait(poll)
            else:
                time.sleep(poll)
        return True

    # ------------------------------------------------------------------ Wi-Fi
    @staticmethod
    def address(host: str, port: int | str | None = None) -> str:
        host = host.strip()
        if re.fullmatch(r".+:\d+", host) and host.count(":") == 1:
            return host
        return f"{host}:{int(port or ADB_WIFI_PORT)}"

    def connect(self, host: str, port: int | str | None = None) -> str:
        """`adb connect host:porta` (debug di rete). Ritorna il testo di adb; AdbError se non riesce."""
        addr = self.address(host, port)
        out = self.run("connect", addr, device=False, timeout=20, check=False)
        if "connected to" not in out.lower():
            raise AdbError(out or tr("connessione a {a} non riuscita", a=addr))
        self.serial = addr
        return out

    def disconnect(self, host: str | None = None, port: int | str | None = None) -> str:
        args = ["disconnect"] + ([self.address(host, port)] if host else [])
        return self.run(*args, device=False, timeout=15, check=False)

    def pair(self, host: str, port: int | str, code: str) -> str:
        """`adb pair host:porta codice` (debug wireless di Android 11+ con codice di accoppiamento)."""
        out = self.run("pair", self.address(host, port), code.strip(), device=False, timeout=30, check=False)
        if "successfully paired" not in out.lower():
            raise AdbError(out or tr("accoppiamento non riuscito"))
        return out

    def enable_tcpip(self, port: int = ADB_WIFI_PORT) -> str:
        """`adb tcpip 5555` sul device collegato via USB: dopo si può staccare il cavo e usare il Wi-Fi."""
        return self.run("tcpip", str(int(port)), timeout=20, check=False)

    def device_ip(self) -> str:
        """IP della TV sulla rete locale (wlan0 o eth0), "" se non si trova."""
        for iface in ("wlan0", "eth0"):
            out = self.shell(f"ip -f inet addr show {iface}", timeout=8)
            m = re.search(r"inet (\d+\.\d+\.\d+\.\d+)", out)
            if m:
                return m.group(1)
        return ""

    # ------------------------------------------------------------------ info
    def identity(self) -> dict:
        """Dati per riconoscere la TV fra una sessione e l'altra (best-effort, senza root)."""
        info = {"serial": self.serial or "", "model": "", "brand": "", "manufacturer": "", "android": "", "sdk": 0,
                "android_id": "", "imei": "", "wifi_mac": "", "bt_mac": "", "read_at": time.time()}
        props = {"ro.product.model": "model", "ro.product.brand": "brand", "ro.product.manufacturer": "manufacturer",
                 "ro.build.version.release": "android"}
        for prop, key in props.items():
            try:
                info[key] = self.shell(f"getprop {prop}", timeout=8).strip()
            except AdbError:
                pass
        try:
            info["sdk"] = self.sdk_int()
        except AdbError:
            pass
        try:
            v = self.shell("settings get secure android_id", timeout=8).strip()
            info["android_id"] = v if re.fullmatch(r"[0-9a-fA-F]{8,32}", v) else ""
        except AdbError:
            pass
        for cmd in ("ip link show wlan0", "cat /sys/class/net/wlan0/address", "cat /sys/class/net/eth0/address"):
            try:
                m = re.search(r"([0-9a-f]{2}(?::[0-9a-f]{2}){5})", self.shell(cmd, timeout=8).lower())
            except AdbError:
                m = None
            if m and m.group(1) not in ("00:00:00:00:00:00", "02:00:00:00:00:00"):
                info["wifi_mac"] = m.group(1)
                break
        try:
            v = self.shell("settings get secure bluetooth_address", timeout=8).strip().lower()
            if re.fullmatch(r"[0-9a-f]{2}(:[0-9a-f]{2}){5}", v):
                info["bt_mac"] = v
        except AdbError:
            pass
        return info

    def sdk_int(self) -> int:
        try:
            return int(self.shell("getprop ro.build.version.sdk").strip())
        except (ValueError, AdbError):
            return 0

    def describe(self) -> str:
        props = {k: self.shell(f"getprop {k}").strip() for k in
                 ("ro.product.manufacturer", "ro.product.model", "ro.build.version.release", "ro.build.version.sdk")}
        return (f"{props['ro.product.manufacturer']} {props['ro.product.model']} - Android "
                f"{props['ro.build.version.release']} (API {props['ro.build.version.sdk']})")

    # ------------------------------------------------------------------ app
    def is_installed(self) -> bool:
        return f"package:{PACKAGE}" in self.shell(f"pm list packages {PACKAGE}")

    def installed_version(self) -> tuple[str, int] | None:
        """(versionName, versionCode) dell'agent installato sulla TV, None se non c'e'."""
        out = self.shell(f"dumpsys package {PACKAGE}", timeout=20)
        name = re.search(r"versionName=(\S+)", out)
        code = re.search(r"versionCode=(\d+)", out)
        if not name and not code:
            return None
        return (name.group(1) if name else "?", int(code.group(1)) if code else 0)

    def install(self, apk: str) -> str:
        # -r: reinstalla mantenendo i dati; -g: concede i permessi runtime dichiarati
        try:
            return self.run("install", "-r", "-g", apk, timeout=240)
        except AdbError as e:
            if "-g" in str(e) or "Unknown option" in str(e):      # Android 5 non conosce sempre -g
                return self.run("install", "-r", apk, timeout=240)
            raise

    def uninstall(self) -> str:
        """Solo su richiesta esplicita: TVSnex non si disinstalla mai da solo."""
        return self.run("uninstall", PACKAGE, check=False)

    def grant_permissions(self) -> list[str]:
        """
        Concede via adb quello che sulla TV richiederebbe il telecomando:
         - ACTIVATE_VPN: pre-autorizza la VPN, così la finestra di consenso non compare
           (alcune TV non ce l'hanno proprio);
         - SYSTEM_ALERT_WINDOW: permesso overlay (molte TV non hanno la schermata per darlo);
         - POST_NOTIFICATIONS su Android 13+;
         - esclusione dall'ottimizzazione batteria (evita che Doze fermi il servizio).
        Ritorna gli avvisi (comandi non riusciti).
        """
        warnings = []
        for op in ("ACTIVATE_VPN", "SYSTEM_ALERT_WINDOW"):
            out = self.shell(f"appops set {PACKAGE} {op} allow")
            if out.strip():
                warnings.append(f"appops {op}: {out.strip()}")
        if self.sdk_int() >= 33:
            out = self.shell(f"pm grant {PACKAGE} android.permission.POST_NOTIFICATIONS")
            if out.strip() and "Exception" in out:
                warnings.append(f"POST_NOTIFICATIONS: {out.strip()}")
        self.shell(f"dumpsys deviceidle whitelist +{PACKAGE}")
        return warnings

    def appops(self) -> str:
        return " | ".join(self.shell(f"appops get {PACKAGE} {op}").strip() or f"{op}: ?"
                          for op in ("ACTIVATE_VPN", "SYSTEM_ALERT_WINDOW"))

    def start_capture(self, lang: str | None = None, delay: int = 5, background: bool = False) -> str:
        """Avvia il monitoraggio: sulla TV compare l'avviso per `delay` secondi (con Annulla), poi
        parte la VPN. `lang`: lingua dell'app sulla TV (la stessa del programma PC)."""
        cmd = f"am start -n {ACTIVITY} -a {ACTION_START} --ei delay {int(delay)}"
        if background:
            cmd += " --ez background true"
        if lang:
            cmd += f" --es lang {lang}"
        return self.shell(cmd)

    def stop_capture(self) -> str:
        """Ferma il monitoraggio senza aprire l'app sulla TV (broadcast a ControlReceiver, agent 1.0.3+).
        Con un agent più vecchio il broadcast non arriva a nessuno: si ripiega sull'activity."""
        ver = self.installed_version()
        if ver and ver[1] < 4:
            return self.shell(f"am start -n {ACTIVITY} -a {ACTION_STOP}")
        return self.shell(f"am broadcast -n {PACKAGE}/.ControlReceiver -a {ACTION_STOP}")

    def service_running(self) -> bool:
        """True se il servizio VPN di cattura è in esecuzione sulla TV."""
        out = self.shell(f"dumpsys activity services {PACKAGE}", timeout=20)
        return "CaptureService" in out

    def vpn_active(self) -> bool:
        """Controlla se la VPN di TVSnex risulta attiva per il sistema."""
        out = self.shell("dumpsys connectivity", timeout=20)
        return PACKAGE in out and "VPN" in out and "CONNECTED" in out

    # ------------------------------------------------------------------ forward
    def forward(self, local_port: int, remote_port: int) -> None:
        """
        `adb forward tcp:L tcp:R`: il server adb sul PC ascolta su localhost:L e ogni
        connessione arriva a 127.0.0.1:R della TV (via USB o Wi-Fi).
        Va rifatto dopo ogni riconnessione (adb dimentica i forward).
        """
        self.run("forward", f"tcp:{local_port}", f"tcp:{remote_port}")

    def remove_forward(self, local_port: int) -> None:
        self.run("forward", "--remove", f"tcp:{local_port}", check=False)

    def cleanup(self, local_port: int) -> list[str]:
        """Ferma la cattura e toglie il forward. L'agent resta installato. Non solleva eccezioni."""
        done = []
        for label, fn in ((tr("cattura fermata"), self.stop_capture),
                          (tr("forward rimosso"), lambda: self.remove_forward(local_port))):
            try:
                fn()
                done.append(label)
            except AdbError as e:
                done.append(f"{label}: " + tr("errore: {e}", e=e))
        return done
