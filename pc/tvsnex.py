#!/usr/bin/env python3
"""TVSnex, programma PC. Uso: python pc/tvsnex.py --help  (Python 3.9+, solo libreria standard)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tvsnex.cli import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
