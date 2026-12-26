# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools[woff]"]
# ///
"""Builds the .woff2 files from the .ttf files without TrueType hinting.

Windows applies the hinting instructions in these fonts and drops strokes
at body text sizes (e.g. 들 is drawn as 늘 at 24px). macOS ignores them.
"""

from pathlib import Path

from fontTools.ttLib import TTFont

HINTING_TABLES = ("cvt ", "fpgm", "prep", "hdmx", "LTSH", "VDMX")
# Grayscale and symmetric smoothing at every size, no grid fitting
GASP_SMOOTH = 0x0002 | 0x0008

for path in sorted(Path(__file__).parent.glob("*.ttf")):
    font = TTFont(path)

    for tag in HINTING_TABLES:
        if tag in font:
            del font[tag]

    glyf = font["glyf"]
    for name in glyf.keys():
        glyf[name].removeHinting()

    maxp = font["maxp"]
    maxp.maxZones = 1
    maxp.maxTwilightPoints = 0
    maxp.maxStorage = 0
    maxp.maxFunctionDefs = 0
    maxp.maxInstructionDefs = 0
    maxp.maxStackElements = 0
    maxp.maxSizeOfInstructions = 0

    if "gasp" in font:
        font["gasp"].version = 1
        font["gasp"].gaspRange = {0xFFFF: GASP_SMOOTH}

    font.flavor = "woff2"
    output = path.with_suffix(".woff2")
    font.save(output)
    print(output.name)
