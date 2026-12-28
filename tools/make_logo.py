"""Generate the Morocco Digital Guides SVG logo (text converted to outlines so it
renders identically everywhere, including in <img> tags and social previews)."""
import math
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "icons"
OUT.mkdir(parents=True, exist_ok=True)

NAVY, TERRA, WHITE = "#172B4D", "#C76B45", "#FFFFFF"


def text_path(font_file, text, size, x, y, tracking=0.0):
    font = TTFont(font_file)
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    upm = font["head"].unitsPerEm
    scale = size / upm
    pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
    cx = x
    for ch in text:
        gname = cmap.get(ord(ch))
        if gname is None:
            continue
        tp = TransformPen(pen, (scale, 0, 0, -scale, cx, y))
        gs[gname].draw(tp)
        cx += gs[gname].width * scale + tracking * size
    return pen.getCommands(), cx


def star(cx, cy, r):
    """Eight-pointed star (khatam) made from two overlapping squares."""
    pts = []
    for k in range(16):
        ang = math.pi / 8 * k - math.pi / 2
        rr = r if k % 2 == 0 else r * 0.7654
        pts.append(f"{cx + rr * math.cos(ang):.2f},{cy + rr * math.sin(ang):.2f}")
    return "M" + " L".join(pts) + " Z"


def mark(cx, cy, r, color, inner):
    return (
        f'<path d="{star(cx, cy, r)}" fill="{color}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r*0.42:.2f}" fill="{inner}"/>'
        f'<path d="{star(cx, cy, r*0.27)}" fill="{color}"/>'
    )


def logo(text_color, inner, fname):
    serif = FONTS / "playfair-display-latin-600-normal.woff2"
    sans = FONTS / "inter-latin-600-normal.woff2"
    d1, end1 = text_path(serif, "Morocco Digital", 30, 64, 34)
    d2, end2 = text_path(sans, "GUIDES", 11.5, 65, 54, tracking=0.32)
    width = math.ceil(max(end1, end2) + 4)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 64" width="{width}" height="64" '
        f'role="img" aria-labelledby="t"><title id="t">Morocco Digital Guides</title>'
        + mark(28, 32, 26, TERRA, inner)
        + f'<path d="{d1}" fill="{text_color}"/>'
        + f'<path d="{d2}" fill="{TERRA}"/>'
        + f'<rect x="{end2 + 8:.1f}" y="49.6" width="{max(0, end1 - end2 - 8):.1f}" height="1.2" fill="{TERRA}" opacity=".55"/>'
        + "</svg>"
    )
    (OUT / fname).write_text(svg, encoding="utf-8")
    return width


w = logo(NAVY, "#FAF9F6", "logo.svg")
logo(WHITE, "#0F1E38", "logo-light.svg")
fav = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    f'<rect width="64" height="64" rx="12" fill="{NAVY}"/>' + mark(32, 32, 24, TERRA, NAVY) + "</svg>"
)
(OUT / "favicon.svg").write_text(fav, encoding="utf-8")
(OUT / "mark.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">' + mark(32, 32, 30, TERRA, "#F1ECE3") + "</svg>",
    encoding="utf-8",
)
print("logo width", w)
