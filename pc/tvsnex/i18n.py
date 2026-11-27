"""Traduzioni dell'interfaccia.

I testi nel codice sono in italiano e passano da tr():

    tr("Connessioni")                       -> "Connections" in inglese
    tr("fidata: {d}", d="example.com")      -> segnaposto con str.format

Le traduzioni stanno in i18n_strings.py (una riga per testo, una colonna per lingua).
Se un testo non è tradotto si usa l'italiano.
"""
from __future__ import annotations

from .i18n_strings import ORDER, STRINGS
from .i18n_pcsnex import PCSNEX_STRINGS
from .i18n_tv import TV_STRINGS

from .i18n_tvwords import fix as _fix_tv

STRINGS.update(PCSNEX_STRINGS)
# nei testi di TVSnex "Config" è il nome della scheda: nelle altre lingue va scritto come la scheda
_tab = STRINGS["Config"]
STRINGS.update({_k: tuple(_t.replace("Config", _tab[_i]) for _i, _t in enumerate(_row))
                for _k, _row in TV_STRINGS.items()})
for _k, _row in list(STRINGS.items()):           # "telefono" -> "TV" nelle lingue riprese da DroidSnex
    STRINGS[_k] = tuple(_fix_tv(ORDER[_i], _t) if _t else _t for _i, _t in enumerate(_row))

LANGUAGES = {
    "it": "Italiano", "en": "English", "de": "Deutsch", "fr": "Français", "es": "Español",
    "nl": "Nederlands", "pl": "Polski", "el": "Ελληνικά", "sq": "Shqip",
}
_current = "it"


def set_language(code: str) -> None:
    global _current
    _current = code if code in LANGUAGES else "it"


def language() -> str:
    return _current


def tr(text: str, **kw) -> str:
    if _current != "it":
        row = STRINGS.get(text)
        if row:
            t = row[ORDER.index(_current)] or row[0]     # lingua mancante: inglese
            if t:
                text = t
    return text.format(**kw) if kw else text
