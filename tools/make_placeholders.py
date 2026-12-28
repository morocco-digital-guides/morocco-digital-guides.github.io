"""Create clearly labelled placeholder WebP files for every photo in images.json
that has not been downloaded yet. Run scripts/fetch-images.py to replace them
with the real Pexels photographs (existing real photos are never overwritten)."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)
items = json.loads((ROOT / "tools" / "images.json").read_text(encoding="utf-8"))


def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/dejavu/DejaVuSans.ttf"]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


try:
    done = set(json.loads((OUT / "downloaded.json").read_text()))
except Exception:
    done = set()
made = 0
for it in items:
    sizes = [480, 960, 1600] + ([2400] if it.get("hero") else [])
    for w in sizes:
        p = OUT / f"{it['name']}-{w}.webp"
        if it["name"] in done:
            continue  # the real photo has been downloaded
        h = round(w / 1.5)
        im = Image.new("RGB", (w, h), (232, 223, 209))
        d = ImageDraw.Draw(im)
        s = w / 960
        d.rectangle([int(24 * s), int(24 * s), w - int(24 * s), h - int(24 * s)], outline=(199, 107, 69), width=max(2, int(3 * s)))
        lines = [("IMAGE PLACEHOLDER", font(int(34 * s)), (23, 43, 77)),
                 (it["name"].replace("-", " "), font(int(24 * s)), (41, 45, 50)),
                 (f"Pexels photo {it['id']} by {it['photographer']}", font(int(18 * s)), (90, 95, 102)),
                 ("Run scripts/fetch-images.py to download", font(int(18 * s)), (164, 83, 47))]
        y = h / 2 - 80 * s
        for text, f, col in lines:
            tw = d.textlength(text, font=f)
            d.text(((w - tw) / 2, y), text, font=f, fill=col)
            y += f.size * 1.7
        im.save(p, "WEBP", quality=60)
        made += 1
print("placeholders written:", made)
