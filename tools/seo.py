# -*- coding: utf-8 -*-
"""
On-page SEO pass for Morocco Digital Guides. Runs after the build on every
generated page (any language) and:

  1. keeps <title> within ~60 characters (drops the brand suffix when it
     would push the title past the limit; per-page overrides below);
  2. keeps meta descriptions within ~155 characters (overrides below), and
     updates the Open Graph, Twitter and JSON-LD copies to match;
  3. allows large previews in the robots meta tag;
  4. adds FAQPage structured data for every article with a FAQ section.

Add an entry to TITLES or DESCRIPTIONS (keyed by page path) when a new page
needs a shorter title or description.
"""
import html
import json
import re
from pathlib import Path

SUFFIX = " | Morocco Digital Guides"
MAX_TITLE = 60

TITLES = {
    "/": "Morocco Digital Guides: Travel Guides & Culture",
    "/travel-tips/": "Morocco Travel Tips: Transport, Stays, Budget & Seasons",
    "/articles/moroccan-culture-traditions-food/": "Moroccan Culture: Traditions, Food & Etiquette Guide",
}

DESCRIPTIONS = {
    "/destinations/sahara-desert/":
        "Visit the Moroccan Sahara: Merzouga and Erg Chebbi, Erg Chigaga, Zagora, desert camps, travel times from Marrakech and Fes, and the best season.",
    "/articles/sahara-desert-morocco-guide/":
        "Before a Sahara trip in Morocco: Merzouga vs Erg Chigaga vs Zagora, how to get there, how long to stay, desert camps, what to pack and when to go.",
    "/articles/moroccan-culture-traditions-food/":
        "Moroccan culture for travellers: languages, faith and festivals, mint tea and dishes to try, crafts, music, hammams and everyday etiquette.",
    "/articles/best-places-to-visit-in-morocco/":
        "The best places to visit in Morocco on a first trip: Marrakech, Fes, Chefchaouen, the Sahara, Essaouira and the Atlas, with 7, 10 and 14-day routes.",
    "/articles/traiteur-tanger-mariage-reception/":
        "Mariage à Tanger : déroulé des festivités, rôle du traiteur, menu traditionnel, formats de réception et questions à poser avant de réserver.",
    "/articles/planificar-ruta-tanger-desierto-marrakech-una-semana/":
        "Viaje de una semana de Tánger a Marrakech por Chefchaouen, Fez y Merzouga: transporte, etapas, alojamiento, presupuesto y preguntas frecuentes.",
    "/articles/circuito-10-dias-marruecos-desde-marrakech/":
        "Circuito circular de diez días desde Marrakech por Rabat, el norte, Mequinez, Fez, el Sahara y Ait Ben Haddou: etapas, ritmo y qué incluye.",
    "/articles/excursion-2-dias-fez-desierto-merzouga/":
        "Escapada de dos días desde Fez a las dunas del Erg Chebbi: ruta por Ifrane, Azrou y Midelt, noche en campamento y qué suele incluir.",
}

ROBOTS = "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def attr(s):
    return html.escape(s, quote=True)


def page_path(root, f):
    rel = f.relative_to(root).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def fix_title(doc, path):
    m = re.search(r"<title>(.*?)</title>", doc, re.S)
    if not m:
        return doc
    old = m.group(1)
    plain = html.unescape(old)
    if path in TITLES:
        new = TITLES[path]
        doc = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda x: x.group(1) + attr(new) + x.group(2), doc)
        doc = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")', lambda x: x.group(1) + attr(new) + x.group(2), doc)
    elif len(plain) > MAX_TITLE and plain.endswith(SUFFIX):
        new = plain[: -len(SUFFIX)]
    else:
        return doc
    return doc.replace(f"<title>{old}</title>", f"<title>{html.escape(new, quote=False)}</title>", 1)


def fix_description(doc, path):
    if path not in DESCRIPTIONS:
        return doc
    new = DESCRIPTIONS[path]
    m = re.search(r'<meta name="description" content="([^"]*)"', doc)
    if not m:
        return doc
    old = html.unescape(m.group(1))
    for prop in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        doc = re.sub(r'(<meta ' + re.escape(prop) + r' content=")[^"]*(")', lambda x: x.group(1) + attr(new) + x.group(2), doc)
    old_json = json.dumps(old, ensure_ascii=False)
    new_json = json.dumps(new, ensure_ascii=False)
    return doc.replace('"description":' + old_json, '"description":' + new_json)


def add_faq_schema(doc):
    if '"FAQPage"' in doc or 'class="faq"' not in doc:
        return doc
    items = re.findall(r"<details><summary>(.*?)</summary>(.*?)</details>", doc, re.S)
    if not items:
        return doc
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(a)}}
            for q, a in items
        ],
    }
    block = '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>\n"
    return doc.replace("</head>", block + "</head>", 1)


def run(root):
    root = Path(root)
    changed = 0
    for f in root.rglob("*.html"):
        if "tools" in f.parts or "node_modules" in f.parts or f.name == "404.html":
            continue
        doc = f.read_text(encoding="utf-8")
        path = page_path(root, f)
        new = fix_title(doc, path)
        new = fix_description(new, path)
        new = new.replace('<meta name="robots" content="index, follow">', f'<meta name="robots" content="{ROBOTS}">')
        if "/articles/" in path:
            new = add_faq_schema(new)
        if new != doc:
            f.write_text(new, encoding="utf-8")
            changed += 1
    print(f"SEO pass: {changed} pages updated.")


if __name__ == "__main__":
    run(Path(__file__).resolve().parent.parent)
