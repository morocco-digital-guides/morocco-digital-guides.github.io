# -*- coding: utf-8 -*-
"""
Build Morocco Digital Guides as a text-only editorial journal.

Runs the normal generator (tools/build.py) with photography switched off,
adds the journal stylesheet (tools/src/journal.css), then tidies the HTML so
no empty image frames, photo credits or image references remain.

Usage (from the project root):   python3 tools/journal.py
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))
import build  # noqa: E402

# 1. No photographs anywhere.
build.img = lambda *a, **k: ""
build.figure = lambda *a, **k: ""
build.credit = lambda *a, **k: ""


# 2. One stylesheet: the base styles followed by the journal layer.
def build_assets():
    css_out = ROOT / "assets" / "css" / "style.min.css"
    js_out = ROOT / "assets" / "js" / "main.min.js"
    css_out.parent.mkdir(parents=True, exist_ok=True)
    js_out.parent.mkdir(parents=True, exist_ok=True)
    combined = TOOLS / "src" / "_combined.css"
    combined.write_text((TOOLS / "src" / "style.css").read_text(encoding="utf-8") + "\n" +
                        (TOOLS / "src" / "journal.css").read_text(encoding="utf-8"), encoding="utf-8")
    esb = shutil.which("esbuild")
    try:
        if not esb:
            raise FileNotFoundError
        subprocess.run([esb, str(combined), "--minify", f"--outfile={css_out}", "--log-level=warning"], check=True)
        subprocess.run([esb, str(TOOLS / "src" / "main.js"), "--minify", f"--outfile={js_out}", "--log-level=warning"], check=True)
    except Exception:
        shutil.copy(combined, css_out)
        shutil.copy(TOOLS / "src" / "main.js", js_out)
    combined.unlink()


build.build_assets = build_assets
build.main()

# 3. Tidy the generated HTML.
OG = build.SITE_URL + "/assets/icons/og-default.png"
RULES = [
    (r'<title>(Morocco Digital Guides: [^<]*?) \| Morocco Digital Guides</title>', r'<title>\1</title>'),
    (r'(<meta name="viewport" content="width=device-width, initial-scale=1">)', r'\1' + '\n<meta name="google-site-verification" content="oKsdpQI5nXWamnJEe_dC8rkeeZVOVBX2BN9xaoIREk0">'),
    (r'<a class="card-media"[^>]*></a>', ""),
    (r'<div class="hero-media"></div>', ""),
    (r'<p class="hero-credit"></p>', ""),
    (r'<figure class="article-hero">.*?</figure>', ""),
    (r'<div class="split-media"></div>', ""),
    (r'<p class="muted" style="font-size:\.85rem">.*?</p>', ""),
    (r'<figure style="margin:0">.*?</figure>', ""),
    (r'<link rel="preload" as="image"[^>]*>\n?', ""),
    (re.escape(build.SITE_URL) + r'/assets/images/[a-z0-9-]+-1600\.webp', OG),
    (r'<meta property="og:image:width" content="1600">', '<meta property="og:image:width" content="1200">'),
    (r'<meta property="og:image:height" content="1067">', '<meta property="og:image:height" content="630">'),
    (r'<meta property="og:image:alt" content="[^"]*">', f'<meta property="og:image:alt" content="{build.SITE_NAME}: {build.TAGLINE}">'),
    (r' Photographs belong to their credited photographers\.', ""),
    (r'<h2 id="photography">About our photography</h2>\s*<p>.*?</p>', ""),
    (r'<h2 id="photos">Photographs</h2>\s*<p>.*?</p>', ""),
    (r'<h2 id="images">Images</h2>\s*<p>.*?</p>', ""),
    (r'Our fonts and images are served from this website itself, so loading a page does not send requests to font or image providers\.',
     'Our fonts are served from this website itself, so loading a page does not send requests to font providers.'),
]
count = 0
for f in ROOT.rglob("*.html"):
    if "tools" in f.parts or "node_modules" in f.parts:
        continue
    s = f.read_text(encoding="utf-8")
    for pat, rep in RULES:
        s = re.sub(pat, rep, s, flags=re.S)
    f.write_text(s, encoding="utf-8")
    count += 1

# 4. Branded social-sharing image (replaces photo previews).
try:
    subprocess.run([sys.executable, str(TOOLS / "make_og.py")], check=True)
except Exception as exc:
    print("og image not generated:", exc)
print(f"Journal build: {count} HTML files tidied.")

# 5. On-page SEO pass (titles, descriptions, robots, FAQ schema).
import seo  # noqa: E402
seo.run(ROOT)
