"""Generate the branded social-sharing image: assets/icons/og-default.png (1200x630)."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "icons" / "og-default.png"
NAVY, DEEP, TERRA, SAND = (23, 43, 77), (15, 30, 56), (199, 107, 69), (243, 201, 181)


def font(names, size):
    for n in names:
        try:
            return ImageFont.truetype(str(n), size)
        except Exception:
            continue
    return ImageFont.load_default()


serif = [ROOT / "assets/fonts/playfair-display-latin-600-normal.woff2",
         "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "DejaVuSerif-Bold.ttf"]
sans = [ROOT / "assets/fonts/inter-latin-500-normal.woff2",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "DejaVuSans.ttf"]

im = Image.new("RGB", (1200, 630), DEEP)
d = ImageDraw.Draw(im)


def star(cx, cy, r):
    pts = []
    for k in range(16):
        a = math.pi / 8 * k - math.pi / 2
        rr = r if k % 2 == 0 else r * 0.7654
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


# faint pattern on the right
for x in range(760, 1260, 96):
    for y in range(-48, 680, 96):
        d.polygon(star(x, y, 26), outline=(58, 52, 66))
d.rectangle([0, 622, 1200, 630], fill=TERRA)
d.polygon(star(110, 140, 44), fill=TERRA)
d.ellipse([110 - 18, 140 - 18, 110 + 18, 140 + 18], fill=DEEP)
d.polygon(star(110, 140, 12), fill=TERRA)
d.text((80, 250), "Morocco Digital Guides", font=font(serif, 76), fill=(255, 255, 255))
d.rectangle([80, 365, 152, 368], fill=TERRA)
d.text((80, 395), "Explore Morocco. Discover More.", font=font(sans, 34), fill=SAND)
d.text((80, 470), "Destinations · Culture · Practical travel guides", font=font(sans, 26), fill=(200, 205, 215))
OUT.parent.mkdir(parents=True, exist_ok=True)
im.save(OUT, "PNG")
print("wrote", OUT)
