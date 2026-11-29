# Fonts

`NotoSansMono-400.woff2` and `NotoSansMono-700.woff2` are subsets of
[Noto Sans Mono](https://github.com/notofonts/latin-greek-cyrillic) (SIL Open Font License 1.1, see
`OFL.txt`), taken from the variable font in google/fonts at `wght` 400 and 700, `wdth` 100.

They're here because Noto Sans Mono is the only open monospace font found that covers the whole
Combining Diacritical Marks block, with `mark` and `mkmk` positioning. With every mark in the same
font as its letter, the browser doesn't fall back to another font for each stacked letter, which
makes laying out the corrupted chapters several times faster. Google Fonts can't be used for this:
its subsets include only about 8 of the 112 marks.

Kept: U+0000–02FF, U+0300–036F, U+0370–04FF, U+1E00–1EFF, and the punctuation, currency, letterlike,
arrow, math, technical, box-drawing and geometric-shape blocks, plus U+FFFD. Rebuild with fontTools:

```sh
fonttools varLib.instancer "NotoSansMono[wdth,wght].ttf" wght=400 wdth=100 -o inst.ttf
pyftsubset inst.ttf --layout-features='*' --flavor=woff2 --output-file=NotoSansMono-400.woff2 \
  --unicodes='U+0000-024F,U+0250-02FF,U+0300-036F,U+0370-03FF,U+0400-04FF,U+1E00-1EFF,U+2000-206F,U+20A0-20CF,U+2100-214F,U+2190-21FF,U+2200-22FF,U+2300-23FF,U+2500-257F,U+25A0-25FF,U+FFFD'
```
