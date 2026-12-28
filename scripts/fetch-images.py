#!/usr/bin/env python3
"""
Download the Morocco Digital Guides photographs from Pexels and build the
optimised WebP files the website uses.

Every photo is listed in tools/images.json with its Pexels ID, page URL and
photographer. The script:

  1. downloads each photo from the official Pexels image CDN
     (images.pexels.com), which is the same file the "Free download" button
     serves on pexels.com;
  2. applies the EXIF rotation and converts it to sRGB;
  3. crops it to a 3:2 frame (the proportion used everywhere on the site);
  4. writes WebP files at 480, 960 and 1600 px wide (and 2400 px for hero
     images) to assets/images/;
  5. regenerates IMAGE-CREDITS.md.

Usage (from the project root):

    python3 -m pip install pillow
    python3 scripts/fetch-images.py            # download everything
    python3 scripts/fetch-images.py --check    # only verify files exist

Photos are used under the Pexels License (https://www.pexels.com/license/).
No API key is needed for this workflow. If you prefer the Pexels API, set
PEXELS_API_KEY in your environment; the script will then look each photo up
through https://api.pexels.com/v1/photos/{id} and use the "original" URL that
the API returns.
"""
import io
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "tools" / "images.json"
OUT = ROOT / "assets" / "images"
WIDTHS = [480, 960, 1600]
HERO_EXTRA = [2400]
RATIO = 3 / 2
QUALITY = 78
UA = "MoroccoDigitalGuides-image-fetch/1.0 (+https://www.pexels.com/license/)"


def sizes_for(item):
    return WIDTHS + (HERO_EXTRA if item.get("hero") else [])


def source_url(item):
    key = os.environ.get("PEXELS_API_KEY")
    if key:
        req = urllib.request.Request(
            f"https://api.pexels.com/v1/photos/{item['id']}",
            headers={"Authorization": key, "User-Agent": UA},
        )
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
        time.sleep(0.4)  # stay well inside the documented rate limit
        return data["src"]["original"]
    return (
        f"https://images.pexels.com/photos/{item['id']}/pexels-photo-{item['id']}.jpeg"
        "?auto=compress&cs=tinysrgb&w=2600"
    )


def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def process(item, raw):
    from PIL import Image, ImageCms, ImageOps

    im = Image.open(io.BytesIO(raw))
    im = ImageOps.exif_transpose(im)
    icc = im.info.get("icc_profile")
    if icc:
        try:
            src = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            dst = ImageCms.createProfile("sRGB")
            im = ImageCms.profileToProfile(im, src, dst, outputMode="RGB")
        except Exception:
            im = im.convert("RGB")
    else:
        im = im.convert("RGB")

    w, h = im.size
    if w / h > RATIO:  # too wide: trim the sides
        nw = int(h * RATIO)
        left = (w - nw) // 2
        im = im.crop((left, 0, left + nw, h))
    else:  # too tall: trim top and bottom, keeping slightly more sky
        nh = int(w / RATIO)
        top = int((h - nh) * 0.45)
        im = im.crop((0, top, w, top + nh))

    for width in sizes_for(item):
        if width > im.width:
            width_eff = im.width
        else:
            width_eff = width
        out = im.resize((width_eff, round(width_eff / RATIO)), Image.LANCZOS)
        out.save(OUT / f"{item['name']}-{width}.webp", "WEBP", quality=QUALITY, method=6)


def write_credits(items):
    lines = [
        "# Image credits",
        "",
        "All photographs on Morocco Digital Guides come from [Pexels](https://www.pexels.com/)",
        "and are used under the [Pexels License](https://www.pexels.com/license/).",
        "Morocco Digital Guides does not claim ownership of these photographs; copyright",
        "remains with the photographers listed below. Files were cropped to 3:2,",
        "resized and converted to WebP for the website.",
        "",
        "| Local file | Photographer | Original on Pexels | Used for |",
        "|---|---|---|---|",
    ]
    for it in items:
        url = f"https://www.pexels.com/photo/{it['slug']}-{it['id']}/"
        lines.append(
            f"| `assets/images/{it['name']}-*.webp` | {it['photographer']} | {url} | {it['alt']} |"
        )
    lines.append("")
    (ROOT / "IMAGE-CREDITS.md").write_text("\n".join(lines), encoding="utf-8")


DONE_FILE = OUT / "downloaded.json"


def downloaded():
    try:
        return set(json.loads(DONE_FILE.read_text()))
    except Exception:
        return set()


def check(items):
    missing = []
    placeholders = []
    done = downloaded()
    for it in items:
        for w in sizes_for(it):
            p = OUT / f"{it['name']}-{w}.webp"
            if not p.exists():
                missing.append(p.name)
            elif it["name"] not in done:
                placeholders.append(p.name)
    print(f"{len(items)} photos in manifest")
    print(f"missing files: {len(missing)}")
    print(f"files that are still placeholders: {len(placeholders)}")
    for m in missing[:20]:
        print("  missing", m)
    return not missing


def main():
    items = json.loads(MANIFEST.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    if "--check" in sys.argv:
        sys.exit(0 if check(items) else 1)
    failed = []
    for n, it in enumerate(items, 1):
        print(f"[{n}/{len(items)}] {it['name']} (Pexels {it['id']}, {it['photographer']})")
        try:
            raw = download(source_url(it))
            process(it, raw)
            done = downloaded()
            done.add(it["name"])
            DONE_FILE.write_text(json.dumps(sorted(done), indent=1))
        except Exception as exc:  # keep going, report at the end
            print("   failed:", exc)
            failed.append(it["name"])
    write_credits(items)
    ok = check(items)
    if failed or not ok:
        print("Failed:", ", ".join(failed))
        sys.exit(1)
    print("Done. All photographs downloaded and optimised.")


if __name__ == "__main__":
    main()
