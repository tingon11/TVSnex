#!/usr/bin/env python3
"""Crea TVSnex.exe (Windows x64) con PyInstaller, in un file unico: pc/dist/TVSnex.exe.

Ripreso da DroidSnex (tools/build_exe.py) e adattato: qui il file unico (--onefile) è il predefinito,
con dentro anche l'APK dell'agent (TVSnex.apk), i manuali e le licenze.

    python pc\\tools\\build_exe.py               # dist\\TVSnex.exe (+ zip con README e licenze)
    python pc\\tools\\build_exe.py --apk         # prima compila l'APK con Gradle, poi l'exe
    python pc\\tools\\build_exe.py --onedir      # cartella dist\\TVSnex\\ invece del file unico
    python pc\\tools\\build_exe.py --console     # exe con la console (per vedere gli errori)

Serve PyInstaller nello stesso Python della GUI (64 bit per un exe x64):  pip install pyinstaller

Il file unico a ogni avvio si estrae in una cartella temporanea: alcuni antivirus lo segnalano per sbaglio.
Per ridurre i falsi positivi lo script non usa UPX e incorpora icona e informazioni di versione Windows.

Cosa NON entra mai nell'exe (dati personali o file scaricati, stanno accanto all'exe e si creano al primo
uso): config.json (contiene le chiavi API), trusted.json, sessions/, captures/, data/ (database DB-IP,
mappa 1:10m, liste), tools/ (adb, scrcpy).
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys

PC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(PC)
ANDROID = os.path.join(REPO, "android")
APK = os.path.join(REPO, "TVSnex.apk")
DIST = os.path.join(PC, "dist")
BUILD = os.path.join(PC, "build")
EXCLUDES = ["unittest", "pydoc", "doctest", "test", "tests", "lib2to3", "xmlrpc", "pdb", "cProfile", "profile",
            "tkinter.test", "distutils", "setuptools", "pip", "numpy", "matplotlib", "scipy", "pandas"]
PRIVATE = ("config.json", "trusted.json", "sessions", "captures", "data", "tools", "logs")


def say(msg: str) -> None:
    print(f"[build] {msg}", flush=True)


def run(cmd: list[str], cwd: str, env: dict | None = None) -> None:
    say(" ".join(cmd))
    subprocess.run(cmd, cwd=cwd, check=True, env=env)


def version() -> str:
    sys.path.insert(0, PC)
    from tvsnex import __version__
    return __version__


def build_apk() -> None:
    """Compila l'APK con lo stesso comando della riga di comando (sceglie da solo un JDK 17/21)."""
    run([sys.executable, os.path.join(PC, "tvsnex.py"), "build"], cwd=REPO)


def version_tuple(v: str) -> tuple[int, int, int, int]:
    nums = [int("".join(c for c in p if c.isdigit()) or 0) for p in v.split(".")]
    return tuple((nums + [0, 0, 0, 0])[:4])  # type: ignore[return-value]


def write_version_info(path: str, ver: str) -> None:
    t = version_tuple(ver)
    txt = f"""# -*- coding: utf-8 -*-
VSVersionInfo(
  ffi=FixedFileInfo(filevers={t}, prodvers={t}, mask=0x3f, flags=0x0, OS=0x40004, fileType=0x1, subtype=0x0, date=(0, 0)),
  kids=[
    StringFileInfo([StringTable('040904B0', [
      StringStruct('CompanyName', 'TVSnex'),
      StringStruct('FileDescription', 'TVSnex - monitor delle connessioni di rete di una TV Android'),
      StringStruct('FileVersion', '{ver}'),
      StringStruct('InternalName', 'TVSnex'),
      StringStruct('LegalCopyright', 'Copyright (c) 2026 Andrea Cumini - GPL-3.0-or-later'),
      StringStruct('OriginalFilename', 'TVSnex.exe'),
      StringStruct('ProductName', 'TVSnex'),
      StringStruct('ProductVersion', '{ver}')])]),
    VarFileInfo([VarStruct('Translation', [1033, 1200])])
  ]
)
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt)


def build_exe(onedir: bool, console: bool) -> str:
    try:
        import PyInstaller  # noqa: F401
    except ImportError:
        sys.exit("PyInstaller non installato:  pip install pyinstaller")
    if sys.maxsize <= 2 ** 32:
        say("ATTENZIONE: Python a 32 bit: l'exe NON sarà x64")
    ver = version()
    os.makedirs(BUILD, exist_ok=True)
    vinfo = os.path.join(BUILD, "version_info.txt")
    write_version_info(vinfo, ver)
    sep = ";" if os.name == "nt" else ":"
    datas = [(os.path.join(PC, "tvsnex", "gui", "assets"), os.path.join("tvsnex", "gui", "assets")),
             (os.path.join(PC, "docs"), "docs")]
    for name in ("LICENSE", "NOTICE", "THIRD_PARTY_NOTICES.md"):
        p = os.path.join(REPO, name)
        if os.path.isfile(p):
            datas.append((p, "."))
    if os.path.isdir(os.path.join(REPO, "LICENSES")):
        datas.append((os.path.join(REPO, "LICENSES"), "LICENSES"))
    if os.path.isfile(APK):
        datas.append((APK, "."))                    # l'agent dentro l'exe: Start lo trova da solo
        say(f"APK dell'agent incluso: {os.path.basename(APK)}")
    else:
        say("ATTENZIONE: TVSnex.apk non trovato: compila prima con --apk (o tvsnex.py build)")
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean",
           "--onedir" if onedir else "--onefile", "--name", "TVSnex", "--noupx",
           "--icon", os.path.join(PC, "tvsnex", "gui", "assets", "tvsnex.ico"),
           "--distpath", DIST, "--workpath", BUILD, "--specpath", BUILD,
           "--collect-all", "customtkinter",
           "--hidden-import", "PIL.ImageTk", "--hidden-import", "PIL._tkinter_finder",
           "--hidden-import", "tkinter.ttk", "--hidden-import", "tkinter.filedialog"]
    if os.name == "nt":
        cmd += ["--version-file", vinfo]
    for m in EXCLUDES:
        cmd += ["--exclude-module", m]
    if not console:
        cmd.append("--windowed")
    for src, dst in datas:
        cmd += ["--add-data", f"{src}{sep}{dst}"]
    cmd.append(os.path.join(PC, "gui.py"))
    run(cmd, cwd=PC)
    ext = ".exe" if os.name == "nt" else ""
    exe = os.path.join(DIST, "TVSnex", "TVSnex" + ext) if onedir else os.path.join(DIST, "TVSnex" + ext)
    if not os.path.isfile(exe):
        sys.exit("PyInstaller non ha prodotto l'eseguibile (vedi i messaggi sopra)")
    if onedir:
        for name in PRIVATE:
            if os.path.exists(os.path.join(DIST, "TVSnex", name)):
                sys.exit(f"dist/TVSnex/{name} non deve stare nella release (dati personali o file scaricati)")
    # zip della release: exe + README + licenze (niente dati personali)
    stage = os.path.join(BUILD, f"TVSnex-{ver}-win-x64")
    shutil.rmtree(stage, ignore_errors=True)
    os.makedirs(stage)
    if onedir:
        shutil.copytree(os.path.join(DIST, "TVSnex"), os.path.join(stage, "TVSnex"))
    else:
        shutil.copy2(exe, stage)
    for name in ("README.md", "LICENSE", "NOTICE"):
        if os.path.isfile(os.path.join(REPO, name)):
            shutil.copy2(os.path.join(REPO, name), stage)
    archive = shutil.make_archive(os.path.join(DIST, f"TVSnex-{ver}-win-x64"), "zip", root_dir=BUILD,
                                  base_dir=os.path.basename(stage))
    say(f"fatto: {exe}  ({os.path.getsize(exe) / 1e6:.1f} MB)  ·  zip: {os.path.basename(archive)}")
    return exe


def main() -> int:
    ap = argparse.ArgumentParser(description="TVSnex: eseguibile Windows (file unico) con l'APK dell'agent")
    ap.add_argument("--apk", action="store_true", help="ricompila l'APK con Gradle prima dell'exe")
    ap.add_argument("--onedir", action="store_true", help="cartella invece del file unico")
    ap.add_argument("--console", action="store_true", help="exe con console (utile per vedere gli errori)")
    a = ap.parse_args()
    if a.apk:
        build_apk()
    build_exe(a.onedir, a.console)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
