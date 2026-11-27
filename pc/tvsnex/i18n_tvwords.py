"""Da "telefono" a "TV" nei testi ripresi da DroidSnex, lingua per lingua.

Le traduzioni di DroidSnex parlano di telefono. Le chiavi italiane e l'inglese sono già state
riscritte; qui si sistemano le altre lingue (casi e generi compresi) quando i testi vengono caricati.
"""
from __future__ import annotations

import re

_RULES: dict[str, list[tuple[str, str]]] = {
    "de": [(r"DES TELEFONS", "DES FERNSEHERS"), (r"TELEFON", "FERNSEHER"), (r"Telefonbildschirm", "Fernsehbildschirm"), (r"verschiedenen Telefonen", "verschiedenen Fernsehern"),
           (r"\bTelefonen\b", "Fernsehern"), (r"\bTelefons\b", "Fernsehers"), (r"\bTelefone\b", "Fernseher"),
           (r"\bTelefon\b", "Fernseher")],
    "fr": [(r"TÉLÉPHONE", "TV"), (r"\b[Tt]éléphones?\b", "TV")],
    "es": [(r"TELÉFONO", "TV"), (r"\b[Tt]eléfonos?\b", "TV")],
    "nl": [(r"Telefoonscherm", "Tv-scherm"), (r"telefoonscherm", "tv-scherm"), (r"\b[Tt]elefoons?\b", "tv")],
    "pl": [(r"TELEFONU", "TELEWIZORA"), (r"TELEFON", "TELEWIZOR"), (r"Odblokuj telefon", "Włącz telewizor"), (r"odblokuj telefon", "włącz telewizor"),
           (r"\bTelefony\b", "Telewizory"), (r"\btelefony\b", "telewizory"), (r"\btelefonów\b", "telewizorów"),
           (r"\btelefonie\b", "telewizorze"), (r"\btelefonu\b", "telewizora"), (r"\btelefonem\b", "telewizorem"),
           (r"\bTelefon\b", "Telewizor"), (r"\btelefon\b", "telewizor")],
    "el": [(r"ΤΟΥ ΤΗΛΕΦΩΝΟΥ", "ΤΗΣ ΤΗΛΕΟΡΑΣΗΣ"), (r"στο τηλέφωνο", "στην τηλεόραση"), (r"το τηλέφωνο", "την τηλεόραση"), (r"του τηλεφώνου", "της τηλεόρασης"),
           (r"ίδιου τηλεφώνου", "ίδιας τηλεόρασης"), (r"κανένα τηλέφωνο", "καμία τηλεόραση"),
           (r"συνδεδεμένο τηλέφωνο", "συνδεδεμένη τηλεόραση"), (r"διαφορετικά τηλέφωνα", "διαφορετικές τηλεοράσεις"),
           (r"Τηλέφωνα", "Τηλεοράσεις"), (r"Τηλέφωνο", "Τηλεόραση"), (r"τηλεφώνου", "τηλεόρασης"),
           (r"τηλέφωνα", "τηλεοράσεις"), (r"τηλέφωνο", "τηλεόραση")],
    "sq": [(r"TELEFONIT", "TELEVIZORIT"), (r"Telefonat", "Televizorët"), (r"\btelefonat\b", "televizorët"), (r"\btelefonin\b", "televizorin"), (r"\btelefonit\b", "televizorit"),
           (r"\btelefoni\b", "televizori"), (r"\btelefona\b", "televizorë"), (r"\bTelefon\b", "Televizor"),
           (r"\btelefon\b", "televizor")],
}
_COMPILED = {lang: [(re.compile(a), b) for a, b in rules] for lang, rules in _RULES.items()}


def fix(lang: str, text: str) -> str:
    for rx, repl in _COMPILED.get(lang, ()):
        text = rx.sub(repl, text)
    return text
