import copy
from fontTools.ttLib import TTFont

base = TTFont("/home/hatch/workspace/metrosong/fonts/MetroSongSC-Medium.ttf")
tc = TTFont("/home/hatch/workspace/metrosong/fonts/MetroSongTC-Medium.ttf")
sans = TTFont("/home/hatch/workspace/metrosans/fonts/MetroSansSC-Semibold.ttf")

bcmap, tccmap, sancmap = base.getBestCmap(), tc.getBestCmap(), sans.getBestCmap()
order = base.getGlyphOrder()
added = 0
for cp, gname in sorted(tccmap.items()):
    if cp in bcmap:
        continue
    new = f"uni{cp:04X}.tc"
    if new in base["glyf"].glyphs:
        new = f"u{cp:X}.tc2"
    base["glyf"].glyphs[new] = copy.deepcopy(tc["glyf"][gname])
    base["hmtx"].metrics[new] = tc["hmtx"][gname]
    order.append(new)
    for sub in base["cmap"].tables:
        if sub.isUnicode() and (sub.format != 4 or cp <= 0xFFFF):
            sub.cmap[cp] = new
    added += 1
base.setGlyphOrder(order)
print("tc-only added", added, "glyphs", len(order))

replaced = 0
for cp, gname in sancmap.items():
    if cp < 0x250 or 0x2000 <= cp < 0x2070:
        if cp in bcmap:
            target = bcmap[cp]
            base["glyf"].glyphs[target] = copy.deepcopy(sans["glyf"][gname])
            base["hmtx"].metrics[target] = sans["hmtx"][gname]
            replaced += 1
print("latin replaced", replaced)

name = base["name"]
old_copy = name.getDebugName(0) or ""
copyright_text = "Copyright © 2026 hekuo. " + old_copy
for nid, val in [(0, copyright_text), (1, "Metro"), (2, "Regular"), (3, "Metro;1.000"),
                 (4, "Metro"), (6, "Metro"), (16, "Metro"), (17, "Regular")]:
    name.setName(val, nid, 3, 1, 0x409)
    name.setName(val, nid, 1, 0, 0)
base["OS/2"].usWeightClass = 600
base.save("/home/hatch/workspace/metrosans/fonts/Metro.ttf")
print("saved")
