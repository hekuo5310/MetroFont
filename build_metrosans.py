from fontTools import ttLib
from fontTools.varLib.instancer import instantiateVariableFont
import copy

def build(src, out, family, ps):
    f = ttLib.TTFont(src)
    instantiateVariableFont(f, {"wght": 600}, inplace=True)
    name = f["name"]
    full = f"{family} Semibold"
    for nid, val in [(1, family), (2, "Semibold"), (3, f"{ps};1.000"), (4, full),
                     (6, ps), (16, family), (17, "Semibold")]:
        name.setName(val, nid, 3, 1, 0x409)
        name.setName(val, nid, 1, 0, 0)
    f["head"].fontRevision = 1.0
    if "OS/2" in f:
        f["OS/2"].usWeightClass = 600
    f.save(out)
    print(out)

build("/home/hatch/workspace/metrosans/NotoSansSC-Variable.ttf",
      "/home/hatch/workspace/metrosans/fonts/MetroSansSC-Semibold.ttf",
      "MetroSans SC", "MetroSansSC-Semibold")
build("/home/hatch/workspace/metrosans/NotoSansTC-Variable.ttf",
      "/home/hatch/workspace/metrosans/fonts/MetroSansTC-Semibold.ttf",
      "MetroSans TC", "MetroSansTC-Semibold")
