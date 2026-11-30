"""Fix U+031A COMBINING LEFT ANGLE ABOVE in a static Noto Sans Mono instance.

Upstream Noto Sans Mono draws U+031A as a spacing glyph: advance 600 (a full cell),
outline at x 115..401, no GDEF mark class and no mark positioning. Every U+031A in the
novel therefore took up a column of its own ("contro ls", "specifi c"). This gives it
zero advance, moves the outline left so it is centred over the previous cell (x = -300,
where a mark with no anchor should sit in a 600-unit monospace font), and classes it as
a mark.

usage: python3 patch_031a.py in.ttf out.ttf
"""
import sys

from fontTools.ttLib import TTFont

font = TTFont(sys.argv[1])
glyph_name = font.getBestCmap()[0x031A]
glyf, hmtx = font["glyf"], font["hmtx"]
glyph = glyf[glyph_name]
assert not glyph.isComposite()
cell = hmtx["o"][0]                                     # 600 in Noto Sans Mono
glyph.recalcBounds(glyf)
shift = -cell // 2 - (glyph.xMin + glyph.xMax) // 2   # centre on -cell/2
glyph.coordinates.translate((shift, 0))
glyph.recalcBounds(glyf)
hmtx[glyph_name] = (0, glyph.xMin)
font["GDEF"].table.GlyphClassDef.classDefs[glyph_name] = 3   # 3 = mark
font.save(sys.argv[2])
print(f"{glyph_name}: advance 0, x {glyph.xMin}..{glyph.xMax}, GDEF class mark")
