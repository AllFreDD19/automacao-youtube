"""Cria fontes/Quadrinho-Um.ttf: só o 1 (bandeira em diagonal e pé) e o 7 (barra larga com dente) (2027-01-01). Na Bangers o 1 é quase igual
ao 7 ("+1 WEEK" era lido "+7 WEEK"; "70%" era lido "10%"). O arte.js usa estes dois no lugar dos da Bangers (unicode-range)."""
from pathlib import Path

from fontTools import subset
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

F = Path(__file__).resolve().parents[2] / "fontes"
f = TTFont(F / "Bangers-Regular.ttf")
s = subset.Subsetter(subset.Options(layout_features=[], name_IDs=[1, 2, 13, 14]))
s.populate(text="17")
s.subset(f)
for ch, larg, pts in (("1", 392, [(8, 4), (30, 142), (132, 152), (214, 530), (106, 452), (74, 590), (266, 730), (400, 738), (284, 166), (372, 174), (352, 36)]),
                      ("7", 440, [(70, 6), (318, 582), (186, 574), (170, 470), (36, 462), (74, 712), (520, 742), (500, 606), (252, 22)])):
    p = TTGlyphPen(None)
    p.moveTo(pts[0])
    [p.lineTo(x) for x in pts[1:]]
    p.closePath()
    g = f.getBestCmap()[ord(ch)]
    f["glyf"][g] = p.glyph()
    f["hmtx"][g] = (larg, min(x for x, _ in pts))
for n in f["name"].names:
    if n.nameID == 1:
        n.string = "Quadrinho Um"
f.save(F / "Quadrinho-Um.ttf")
