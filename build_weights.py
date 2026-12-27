"""Build Regular/Medium/Bold weights for MetroSans and Metro (all-in-one)."""
import copy, os, urllib.request
import pathops
from fontTools import ttLib
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.ttGlyphPen import TTGlyphPen

CACHE = os.path.expanduser("~/workspace/metrosans")
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
SOURCES = {
    "sansSC": ("NotoSansSC-Variable.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf"),
    "sansTC": ("NotoSansTC-Variable.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanstc/NotoSansTC%5Bwght%5D.ttf"),
    "serifSC": ("NotoSerifSC-Variable.ttf", "https://github.com/google/fonts/raw/main/ofl/notoserifsc/NotoSerifSC%5Bwght%5D.ttf"),
    "serifTC": ("NotoSerifTC-Variable.ttf", "https://github.com/google/fonts/raw/main/ofl/notoseriftc/NotoSerifTC%5Bwght%5D.ttf"),
}
# weight -> (label, g stem left x, g hook inner y)
WEIGHTS = {400: ("Regular", 462, -150), 500: ("Medium", 445, -140), 600: ("Semibold", 425, -132), 700: ("Bold", 405, -115)}

def source(key):
    fn, url = SOURCES[key]
    for d in (CACHE, os.path.expanduser("~/workspace/your_files/mtr-font")):
        p = os.path.join(d, fn)
        if os.path.exists(p):
            return p
    p = os.path.join(CACHE, fn)
    urllib.request.urlretrieve(url, p)
    return p

def instantiate(key, weight):
    f = ttLib.TTFont(source(key))
    instantiateVariableFont(f, {"wght": weight}, inplace=True)
    return f

def rename(f, family, label, weight):
    name = f["name"]
    old = name.getDebugName(0) or ""
    if "hekuo" not in old:
        old = "Copyright © 2026 hekuo. " + old
    ps = family.replace(" ", "") + "-" + label
    full = family if label == "Regular" else f"{family} {label}"
    for nid, val in [(0, old), (1, family), (2, label), (3, f"{ps};1.000"),
                     (4, full), (6, ps), (16, family), (17, label)]:
        name.setName(val, nid, 3, 1, 0x409)
        name.setName(val, nid, 1, 0, 0)
    f["OS/2"].usWeightClass = weight
    if weight == 700:
        f["head"].macStyle |= 1
        f["OS/2"].fsSelection |= 0x20
        f["OS/2"].fsSelection &= ~0x40

def glyph_path(font, gname):
    glyf = font["glyf"]
    coords, ends, flags = glyf[gname].getCoordinates(glyf)
    path, start = pathops.Path(), 0
    for end in ends:
        pts = [(coords[i], flags[i] & 1) for i in range(start, end + 1)]
        start = end + 1
        if not pts[0][1]:
            if pts[-1][1]:
                pts = [pts[-1]] + pts[:-1]
            else:
                mx = ((pts[0][0][0] + pts[-1][0][0]) // 2, (pts[0][0][1] + pts[-1][0][1]) // 2)
                pts = [(mx, 1)] + pts
        path.moveTo(*pts[0][0])
        i = 1
        while i < len(pts):
            (x, y), on = pts[i]
            if on:
                path.lineTo(x, y); i += 1
            else:
                nxt = pts[(i + 1) % len(pts)]
                if nxt[1]:
                    path.quadTo(x, y, *nxt[0]); i += 2
                else:
                    mx = ((x + nxt[0][0]) // 2, (y + nxt[0][1]) // 2)
                    path.quadTo(x, y, *mx); i += 1
        path.close()
    return path

def redraw_g(font, stem_x, hook_y):
    bowl = glyph_path(font, "o")
    o = font["glyf"]["o"]; o.recalcBounds(font["glyf"])
    sx = (545 - 45) / (o.xMax - o.xMin)
    bowl = bowl.transform(sx, 0, 0, 1, 45 - o.xMin * sx, 0)
    tail = pathops.Path()
    tail.moveTo(stem_x, 555); tail.lineTo(556, 555); tail.lineTo(556, -70)
    tail.cubicTo(556, -180, 470, -238, 340, -248)
    tail.cubicTo(260, -254, 190, -250, 138, -238)
    tail.lineTo(163, hook_y)
    tail.cubicTo(230, hook_y + 14, 330, hook_y + 14, 390, -70)
    tail.cubicTo(stem_x - 10, -50, stem_x, -20, stem_x, 30)
    tail.close()
    result = pathops.op(bowl, tail, pathops.PathOp.UNION)
    result.simplify()
    pen = TTGlyphPen(font.getGlyphSet())
    result.draw(pen)
    glyph = pen.glyph()
    glyph.recalcBounds(font["glyf"])
    font["glyf"]["g"] = glyph

def merge_metro(song_sc, song_tc, sans_sc, label, weight):
    base = song_sc
    bcmap, tccmap, sancmap = base.getBestCmap(), song_tc.getBestCmap(), sans_sc.getBestCmap()
    order = base.getGlyphOrder()
    for g in order:
        if g not in base["hmtx"].metrics:
            base["hmtx"].metrics[g] = base["hmtx"][g]
    for cp, gname in sorted(tccmap.items()):
        if cp in bcmap:
            continue
        new = f"uni{cp:04X}.tc"
        while new in base["glyf"].glyphs or new in order:
            new += "x"
        base["glyf"].glyphs[new] = copy.deepcopy(song_tc["glyf"][gname])
        base["hmtx"].metrics[new] = song_tc["hmtx"][gname]
        order.append(new)
        for sub in base["cmap"].tables:
            if sub.isUnicode() and (sub.format != 4 or cp <= 0xFFFF):
                sub.cmap[cp] = new
    added_metrics = {g: base["hmtx"].metrics[g] for g in order if g in base["hmtx"].metrics}
    base.setGlyphOrder(order)
    for g, m in added_metrics.items():
        base["hmtx"].metrics[g] = m
    for cp, gname in sancmap.items():
        if (cp < 0x250 or 0x2000 <= cp < 0x2070) and cp in bcmap:
            target = bcmap[cp]
            base["glyf"].glyphs[target] = copy.deepcopy(sans_sc["glyf"][gname])
            base["hmtx"].metrics[target] = sans_sc["hmtx"][gname]
    rename(base, "Metro", label, weight)
    for tag in ("hmtx", "vmtx"):
        if tag in base:
            for g in base.getGlyphOrder():
                if g not in base[tag].metrics:
                    base[tag].metrics[g] = (1000, 0)
    return base

import sys
todo = {int(a): WEIGHTS[int(a)] for a in sys.argv[1:]} if len(sys.argv) > 1 else WEIGHTS
for weight, (label, stem_x, hook_y) in todo.items():
    sans = {}
    for region in ("SC", "TC"):
        f = instantiate("sans" + region, weight)
        redraw_g(f, stem_x, hook_y)
        rename(f, f"MetroSans {region}", label, weight)
        out = os.path.join(FONTS, f"MetroSans{region}-{label}.ttf")
        f.save(out); print(out)
        sans[region] = f
    song_sc = instantiate("serifSC", weight)
    song_tc = instantiate("serifTC", weight)
    metro = merge_metro(song_sc, song_tc, sans["SC"], label, weight)
    out = os.path.join(FONTS, f"Metro-{label}.ttf")
    metro.save(out); print(out)
