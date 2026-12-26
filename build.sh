#!/bin/sh
# Requires uv: run `mise install`, or see https://docs.astral.sh/uv/
set -eu
cd "$(dirname "$0")"

# Defaults, except:
# --no-hinting: hinting can drop strokes (e.g. 들 → 늘 in Myeongjo Medium at 24px, FreeType)
# --glyphs='*': keep every glyph; --unicodes='*' drops the ones without a code point
# --notdef-outline: keep the box shown for missing characters
# --name-languages='*': keep the Korean font and designer names
basename -s .ttf *.ttf | xargs -P 6 -I{} \
	uvx --from 'fonttools[woff]==4.69.1' pyftsubset {}.ttf \
	--output-file={}.woff2 \
	--flavor=woff2 \
	--no-hinting \
	--glyphs='*' \
	--notdef-outline \
	--name-languages='*'
