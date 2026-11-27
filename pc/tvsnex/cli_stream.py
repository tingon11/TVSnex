"""Client dello stream JSON-lines dell'agent, con riconnessione automatica.

Ripreso da DroidSnex (pc/droidsnex/stream.py) con una differenza voluta: qui il
client NON riavvia mai la cattura sulla TV. Se l'agent si è fermato (watchdog,
crash, stop manuale) resta fermo, come da requisito.
"""
from __future__ import annotations

import json
import socket
import threading
from typing import Callable

from .adb import Adb, AdbError

HEARTBEAT_TIMEOUT = 15.0   # l'agent invia un "ping" ogni 5 s se non ci sono eventi


class StreamClient(threading.Thread):
    """
    Si collega a 127.0.0.1:port (lato PC dell'`adb forward`) e consegna ogni evento a
    `on_event`. All'apertura chiede il watchdog: se questo PC resta scollegato per
    `watchdog` secondi, il servizio sulla TV si ferma da solo.

    Se la connessione cade: aspetta che la TV torni visibile ad adb, rifà il forward
    e si ricollega chiedendo gli eventi persi ({"cmd":"since","seq":<ultimo visto>}).
    """

    def __init__(self, port: int, on_event: Callable[[dict], None], on_status: Callable[[str, str], None],
                 adb: Adb | None, remote_port: int, watchdog: int):
        super().__init__(daemon=True, name="StreamClient")
        self.port, self.remote_port = port, remote_port
        self.on_event, self.on_status, self.adb = on_event, on_status, adb
        self.watchdog = watchdog
        self.last_seq = 0
        self.connected = False
        self.vpn_on: bool | None = None
        self.instance: str | None = None
        self.agent_stopped = threading.Event()
        self._stop = threading.Event()
        self._sock: socket.socket | None = None

    def stop(self):
        self._stop.set()
        try:
            if self._sock:
                self._sock.close()
        except OSError:
            pass

    def run(self):
        failures = 0
        while not self._stop.is_set():
            got = False
            try:
                got = self._session()
            except (OSError, ValueError) as e:
                if not self._stop.is_set():
                    self.on_status(f"connessione persa: {e}", "err")
            self.connected = False
            if self._stop.is_set() or self.agent_stopped.is_set():
                break
            failures = 0 if got else failures + 1
            self._recover(failures)
            self._stop.wait(min(5.0, 0.5 * (2 ** min(failures, 4))) if failures else 0.5)

    def _session(self) -> bool:
        s = socket.create_connection(("127.0.0.1", self.port), timeout=5)
        self._sock = s
        got_hello = False
        try:
            s.settimeout(HEARTBEAT_TIMEOUT)
            cmd = {"cmd": "since", "seq": self.last_seq}
            if self.watchdog:
                cmd["watchdog"] = self.watchdog
            s.sendall((json.dumps(cmd) + "\n").encode())
            buf = b""
            while not self._stop.is_set():
                try:
                    chunk = s.recv(65536)
                except socket.timeout:
                    self.on_status("nessun dato dalla TV da 15 s, riconnessione...", "err")
                    return got_hello
                if not chunk:
                    # Con `adb forward` attivo ma nessun server sulla TV, adb accetta
                    # la connessione e la chiude subito: arriviamo qui.
                    if not got_hello:
                        self.on_status("l'agent sulla TV non risponde (monitoraggio fermo?)", "err")
                    return got_hello
                buf += chunk
                while b"\n" in buf:
                    line, buf = buf.split(b"\n", 1)
                    if not line.strip():
                        continue
                    try:
                        ev = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    kind = ev.get("ev")
                    if kind == "hello":
                        got_hello = True
                        self.connected = True
                        self.vpn_on = ev.get("vpn")
                        inst = ev.get("instance")
                        if self.instance is not None and inst != self.instance and self.last_seq > 0:
                            # agent riavviato: la numerazione riparte da 1
                            self.instance, self.last_seq = inst, 0
                            return True
                        self.instance = inst
                        self.on_status(f"collegato alla TV (eventi recuperati: {ev.get('replay', 0)}, "
                                       f"watchdog {self.watchdog or 'spento'} s)", "ok")
                        continue
                    if kind in ("ping", "status"):
                        self.vpn_on = ev.get("vpn", self.vpn_on)
                    seq = ev.get("seq")
                    if isinstance(seq, int):
                        if seq <= self.last_seq:
                            continue        # duplicato già ricevuto
                        self.last_seq = seq
                    try:
                        self.on_event(ev)
                    except Exception as e:   # un errore di visualizzazione non deve chiudere lo stream
                        self.on_status(f"errore nel gestire un evento: {e}", "err")
                    if kind == "status" and ev.get("vpn") is False:
                        self.agent_stopped.set()
                        return got_hello
        finally:
            try:
                s.close()
            except OSError:
                pass
        return got_hello

    def _recover(self, failures: int):
        if not self.adb:
            return
        try:
            if not self.adb.is_online():
                self.on_status("TV non raggiungibile da adb: in attesa che torni...", "err")
                if not self.adb.wait_for_device(self._stop):
                    return
                self.on_status("TV di nuovo raggiungibile", "ok")
            self.adb.forward(self.port, self.remote_port)
            # Dopo qualche tentativo a vuoto controlliamo se il servizio c'è ancora:
            # se si è fermato (watchdog scaduto, crash) non ha senso insistere.
            if failures >= 3 and not self.adb.service_running():
                self.on_status("il servizio di monitoraggio sulla TV non è più attivo", "err")
                self.agent_stopped.set()
                self._stop.set()
        except AdbError as e:
            self.on_status(f"adb: {e}", "err")
            self._stop.wait(1)
