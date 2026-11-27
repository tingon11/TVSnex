#!/usr/bin/env python3
"""Icona, banner della TV e logo dell'app Android ricavati dal logo del programma PC.

Parte da pc/tvsnex/gui/assets/logo.png (scritta "TVSnex") e tvsnex.png (icona), prodotti da
tools/make_logo.py, così app e programma hanno lo stesso logo.

    python tools/make_android_icons.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PC = Path(__file__).resolve().parent.parent
ASSETS = PC / "tvsnex" / "gui" / "assets"
RES = PC.parent / "android" / "app" / "src" / "main" / "res"
BG = (7, 9, 12, 255)                 # stesso sfondo scuro del programma e dell'app
DIM = (110, 124, 140, 255)
ICON_SIZES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}


def fit(img: Image.Image, width: int) -> Image.Image:
    return img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)


def mono(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for name in ("consola.ttf", "DejaVuSansMono.ttf", "cour.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main() -> int:
    logo = Image.open(ASSETS / "logo.png").convert("RGBA")
    icon = Image.open(ASSETS / "tvsnex.png").convert("RGBA")

    # icona del launcher (telefono / box)
    for dens, px in ICON_SIZES.items():
        d = RES / f"mipmap-{dens}"
        d.mkdir(parents=True, exist_ok=True)
        icon.resize((px, px), Image.LANCZOS).save(d / "ic_launcher.png", optimize=True)

    # banner Android TV: 320x180 (xhdpi), scritta TVSnex al centro e sottotitolo
    banner = Image.new("RGBA", (320, 180), BG)
    word = fit(logo, 250)
    banner.alpha_composite(word, ((320 - word.width) // 2, 62 - word.height // 2 + 6))
    dr = ImageDraw.Draw(banner)
    f = mono(15)
    text = "network monitor"
    tb = dr.textbbox((0, 0), text, font=f)
    dr.text(((320 - (tb[2] - tb[0])) // 2, 112), text, fill=DIM, font=f)
    (RES / "drawable-xhdpi").mkdir(parents=True, exist_ok=True)
    banner.convert("RGB").save(RES / "drawable-xhdpi" / "banner.png", optimize=True)

    # logo per l'intestazione dell'app (alto 120 px: nitido anche sulle TV 4K)
    (RES / "drawable-nodpi").mkdir(parents=True, exist_ok=True)
    fit(logo, round(logo.width * 120 / logo.height)).save(RES / "drawable-nodpi" / "logo_wordmark.png", optimize=True)
    print("icone, banner e logo in", RES)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
