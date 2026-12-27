import pathops
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen

def glyph_path(font, name):
    glyf = font["glyf"]
    g = glyf[name]
    coords, ends, flags = g.getCoordinates(glyf)
    path = pathops.Path()
    start = 0
    for end in ends:
        pts = [(coords[i], flags[i] & 1) for i in range(start, end + 1)]
        start = end + 1
        # rotate so first point is on-curve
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

def redraw(path_in):
    font = TTFont(path_in)
    bowl = glyph_path(font, "o")
    sx = (545 - 45) / (574 - 46)
    tx = 45 - 46 * sx
    bowl = bowl.transform(sx, 0, 0, 1, tx, 0)
    tail = pathops.Path()
    tail.moveTo(425, 555)
    tail.lineTo(556, 555)
    tail.lineTo(556, -70)
    tail.cubicTo(556, -180, 470, -238, 340, -248)
    tail.cubicTo(260, -254, 190, -250, 138, -238)
    tail.lineTo(163, -132)
    tail.cubicTo(230, -118, 330, -118, 390, -70)
    tail.cubicTo(415, -50, 425, -20, 425, 30)
    tail.close()
    result = pathops.op(bowl, tail, pathops.PathOp.UNION)
    result.simplify()
    pen = TTGlyphPen(font.getGlyphSet())
    result.draw(pen)
    glyph = pen.glyph()
    glyph.recalcBounds(font["glyf"])
    font["glyf"]["g"] = glyph
    font.save(path_in)
    print(path_in, glyph.xMin, glyph.yMin, glyph.xMax, glyph.yMax)

for p in ["/home/hatch/workspace/metrosans/fonts/MetroSansSC-Semibold.ttf",
          "/home/hatch/workspace/metrosans/fonts/MetroSansTC-Semibold.ttf"]:
    redraw(p)
