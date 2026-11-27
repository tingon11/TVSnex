"""TVSnex - programma PC per il monitoraggio delle connessioni di una TV Android via adb (USB o Wi-Fi)."""
__version__ = "1.0.0"
PACKAGE = "com.tvsnex.agent"
ACTIVITY = f"{PACKAGE}/.MainActivity"
ACTION_START = f"{PACKAGE}.START"
ACTION_STOP = f"{PACKAGE}.STOP"
DEFAULT_PORT = 8888
AGENT_PORT = DEFAULT_PORT
LOG_DIR = f"/sdcard/Android/data/{PACKAGE}/files/logs"
ADB_WIFI_PORT = 5555
