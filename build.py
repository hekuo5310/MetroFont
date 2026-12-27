#!/usr/bin/env python3
"""Build MetroSong TC/SC from Noto Serif TC/SC variable fonts.

Downloads the variable fonts from the google/fonts repository,
instantiates weight 600 (Medium), renames the family to MetroSong,
and writes static TTFs to fonts/.
"""
import os
import urllib.request

from fontTools import ttLib
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCES = [
    (
        "https://github.com/google/fonts/raw/main/ofl/notoseriftc/"
        "NotoSerifTC%5Bwght%5D.ttf",
        "MetroSong TC",
        "MetroSongTC-Medium",
    ),
    (
        "https://github.com/google/fonts/raw/main/ofl/notoserifsc/"
        "NotoSerifSC%5Bwght%5D.ttf",
        "MetroSong SC",
        "MetroSongSC-Medium",
    ),
]


def build(url, family, psname):
    src = os.path.join(ROOT, f"{psname}-variable.ttf")
    if not os.path.exists(src):
        print("downloading", url)
        urllib.request.urlretrieve(url, src)
    font = ttLib.TTFont(src)
    instantiateVariableFont(font, {"wght": 600}, inplace=True)
    name = font["name"]
    for name_id, value in [
        (1, family),
        (2, "Medium"),
        (4, f"{family} Medium"),
        (6, psname),
        (16, family),
        (17, "Medium"),
    ]:
        name.setName(value, name_id, 3, 1, 0x409)
        name.setName(value, name_id, 1, 0, 0)
    font["head"].fontRevision = 1.0
    out = os.path.join(ROOT, "fonts", f"{psname}.ttf")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    font.save(out)
    print("built", out)


if __name__ == "__main__":
    for url, family, psname in SOURCES:
        build(url, family, psname)
