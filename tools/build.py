# -*- coding: utf-8 -*-
"""
Static site generator for Morocco Digital Guides.

Usage (from the project root):
    python3 tools/build.py

Edit SITE_URL / CONTACT_EMAIL below before publishing, then rebuild.
Pages are written as folder/index.html so GitHub Pages serves clean URLs.
Internal links are written relative, so the site also works from a project
sub-folder (https://USERNAME.github.io/REPO/), as long as SITE_URL matches.
"""
import datetime as dt
import html
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from articles import ARTICLES, AUTHOR  # noqa: E402
from pages import (DESTINATIONS, page_about, page_contact, page_culture,  # noqa: E402
                   page_editorial, page_privacy, page_terms, page_things,
                   page_tips)

# ---------------------------------------------------------------- settings
SITE_URL = "https://morocco-digital-guides.github.io"   # no trailing slash; add /REPO for project sites
BASE_PATH = "/"                           # "/" for USERNAME.github.io, "/REPO/" for a project site
SITE_NAME = "Morocco Digital Guides"
TAGLINE = "Explore Morocco. Discover More."
CONTACT_EMAIL = "YOUR-EMAIL@example.com"  # replace with the address you want readers to use
BUILD_DATE = "2026-12-28"
LOCALE = "en_GB"
LOCALES = {"en": "en_GB", "fr": "fr_FR", "es": "es_ES"}
FR_MONTHS = ["janvier", "f\u00e9vrier", "mars", "avril", "mai", "juin", "juillet", "ao\u00fbt", "septembre", "octobre", "novembre", "d\u00e9cembre"]
# Interface labels for articles written in French (lang="fr"); English pages are unchanged.
FR_LABELS = [
    ('aria-label="Share this article"', 'aria-label="Partager cet article"'),
    ('<span class="share-label">Share</span>', '<span class="share-label">Partager</span>'),
    ('<span>Copy link</span>', '<span>Copier le lien</span>'),
    ('<h2 id="sources-h">Further reading</h2>', '<h2 id="sources-h">Pour aller plus loin</h2>'),
    ('Practical details such as opening hours, prices and entry rules change; please confirm them with official sources before you travel.', 'Les informations pratiques (horaires, tarifs, conditions) peuvent \u00e9voluer ; v\u00e9rifiez-les aupr\u00e8s des sources officielles.'),
    ('<span>By <strong>', '<span>Par <strong>'),
    ('<span>Published <time', '<span>Publi\u00e9 le <time'),
    ('<span>Updated <time', '<span>Mis \u00e0 jour le <time'),
    (' min read</span>', ' min de lecture</span>'),
    ('<h2 id="toc-h">In this guide</h2>', '<h2 id="toc-h">Dans ce guide</h2>'),
    ('Our guides are researched and edited according to our <a href="/editorial-policy/">editorial policy</a>. Spotted something out of date? <a href="/contact/">Tell us</a>.', 'Nos guides sont r\u00e9dig\u00e9s et v\u00e9rifi\u00e9s selon notre <a href="/editorial-policy/">charte \u00e9ditoriale</a>. Une information n\u2019est plus \u00e0 jour ? <a href="/contact/">\u00c9crivez-nous</a>.'),
    ('<span class="kicker">Keep reading</span><h2 id="related-h">Related articles</h2></div><a class="text-link" href="/blog/">All articles</a>', '<span class="kicker">\u00c0 lire aussi</span><h2 id="related-h">Articles li\u00e9s</h2></div><a class="text-link" href="/blog/">Tous les articles</a>'),
]

ES_MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
# Interface labels for articles written in Spanish (lang="es").
ES_LABELS = [
    ('aria-label="Share this article"', 'aria-label="Compartir este art\u00edculo"'),
    ('<span class="share-label">Share</span>', '<span class="share-label">Compartir</span>'),
    ('<span>Copy link</span>', '<span>Copiar enlace</span>'),
    ('<h2 id="sources-h">Further reading</h2>', '<h2 id="sources-h">Para saber m\u00e1s</h2>'),
    ('Practical details such as opening hours, prices and entry rules change; please confirm them with official sources before you travel.', 'La informaci\u00f3n pr\u00e1ctica (horarios, precios, condiciones) puede cambiar; confirma los datos con fuentes oficiales antes de viajar.'),
    ('<span>By <strong>', '<span>Por <strong>'),
    ('<span>Published <time', '<span>Publicado el <time'),
    ('<span>Updated <time', '<span>Actualizado el <time'),
    (' min read</span>', ' min de lectura</span>'),
    ('<h2 id="toc-h">In this guide</h2>', '<h2 id="toc-h">En esta gu\u00eda</h2>'),
    ('Our guides are researched and edited according to our <a href="/editorial-policy/">editorial policy</a>. Spotted something out of date? <a href="/contact/">Tell us</a>.', 'Nuestras gu\u00edas se documentan y revisan seg\u00fan nuestra <a href="/editorial-policy/">pol\u00edtica editorial</a>. \u00bfHas visto algo desactualizado? <a href="/contact/">Escr\u00edbenos</a>.'),
    ('<span class="kicker">Keep reading</span><h2 id="related-h">Related articles</h2></div><a class="text-link" href="/blog/">All articles</a>', '<span class="kicker">Sigue leyendo</span><h2 id="related-h">Art\u00edculos relacionados</h2></div><a class="text-link" href="/blog/">Todos los art\u00edculos</a>'),
]
LABELS = {"fr": FR_LABELS, "es": ES_LABELS}
MONTHS = {"fr": FR_MONTHS, "es": ES_MONTHS}

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
IMAGES = {i["name"]: i for i in json.loads((TOOLS / "images.json").read_text(encoding="utf-8"))}
ART = {a["slug"]: a for a in ARTICLES}
SITEMAP = []

NAV = [
    ("home", "Home", "/"),
    ("destinations", "Destinations", "/destinations/"),
    ("travel-guides", "Travel Guides", "/travel-guides/"),
    ("culture", "Culture", "/culture/"),
    ("things-to-do", "Things to Do", "/things-to-do/"),
    ("travel-tips", "Travel Tips", "/travel-tips/"),
    ("about", "About", "/about/"),
]

esc = html.escape


# ---------------------------------------------------------------- helpers
def fmt_date(iso, lang="en"):
    d = dt.date.fromisoformat(iso)
    if lang == "es":
        return f"{d.day} de {ES_MONTHS[d.month - 1]} de {d.year}"
    if lang == "fr":
        return f"{d.day} {FR_MONTHS[d.month - 1]} {d.year}"
    return d.strftime("%-d %B %Y")


def abs_url(path):
    return SITE_URL + path


def credit(name, short=False):
    im = IMAGES[name]
    url = f"https://www.pexels.com/photo/{im['slug']}-{im['id']}/"
    return f'Photo: <a href="{url}" rel="noopener" target="_blank">{esc(im["photographer"])}</a> / Pexels'


def widths(name):
    return [480, 960, 1600] + ([2400] if IMAGES[name].get("hero") else [])


def srcset(name):
    return ", ".join(f"/assets/images/{name}-{w}.webp {w}w" for w in widths(name))


def img(name, sizes="100vw", eager=False, alt=None, cls=None):
    im = IMAGES[name]
    a = im["alt"] if alt is None else alt
    attrs = [
        f'src="/assets/images/{name}-960.webp"',
        f'srcset="{srcset(name)}"',
        f'sizes="{sizes}"',
        'width="1600" height="1067"',
        f'alt="{esc(a)}"',
        'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"',
        'decoding="async"',
    ]
    if cls:
        attrs.append(f'class="{cls}"')
    return "<img " + " ".join(attrs) + ">"


def figure(name, caption):
    return (f'<figure>{img(name, "(max-width: 760px) 100vw, 740px")}'
            f'<figcaption>{caption} {credit(name)}</figcaption></figure>')


def word_count(s):
    return len(re.sub(r"<[^>]+>", " ", s).split())


def reading_time(a):
    return max(1, math.ceil(word_count(a["intro"] + a["key_answer"] + a["body"]) / 220))


STAR = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 1.5l2.6 3.9 4.6-.9-.9 4.6 3.9 2.6-3.9 2.6.9 4.6-4.6-.9L12 22.5l-2.6-3.9-4.6.9.9-4.6L1.8 12l3.9-2.6-.9-4.6 4.6.9z"/></svg>')
ORNAMENT = f'<div class="ornament" aria-hidden="true">{STAR}</div>'

ICONS = {
    "transport": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="3" width="16" height="14" rx="3"/><path d="M4 11h16M8 21l1.5-4M16 21l-1.5-4"/><circle cx="8.5" cy="14" r=".8" fill="currentColor"/><circle cx="15.5" cy="14" r=".8" fill="currentColor"/></svg>',
    "stay": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 20V10l9-6 9 6v10"/><path d="M9 20v-6a3 3 0 0 1 6 0v6"/></svg>',
    "budget": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M16 14.5h2"/><path d="M6 6l9-3 1.5 3"/></svg>',
    "season": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    "advice": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>',
    "link": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
}


def article_card(a, heading="h3", sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 400px", featured=False):
    url = f"/articles/{a['slug']}/"
    cls = "card card--featured" if featured else "card"
    s = "(max-width: 860px) 100vw, 700px" if featured else sizes
    return (
        f'<article class="{cls}">'
        f'<a class="card-media" href="{url}" tabindex="-1" aria-hidden="true">{img(a["image"], s)}</a>'
        f'<div class="card-body">'
        f'<a class="card-cat" href="{a["category_url"]}">{esc(a["category"])}</a>'
        f'<{heading}><a href="{url}">{esc(a["title"])}</a></{heading}>'
        f'<p>{esc(a["desc"])}</p>'
        f'<div class="card-foot"><time datetime="{a["published"]}">{fmt_date(a["published"])}</time>'
        f'<a class="text-link" href="{url}" aria-label="Read more: {esc(a["title"])}">Read more</a></div>'
        f'</div></article>'
    )


def dest_card(d, heading="h3"):
    return (
        f'<a class="dest-card" href="/destinations/{d["slug"]}/">'
        f'{img(d["card_image"], "(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 400px")}'
        f'<div class="dest-card-body"><span class="dest-card-region">{esc(d["region"])}</span>'
        f'<{heading}>{esc(d["name"])}</{heading}><p>{esc(d["teaser"])}</p></div></a>'
    )


def breadcrumbs_html(crumbs, light=False):
    items = []
    for i, (name, url) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li><span aria-current="page">{esc(name)}</span></li>')
        else:
            items.append(f'<li><a href="{url}">{esc(name)}</a></li>')
    cls = "breadcrumbs breadcrumbs--light" if light else "breadcrumbs"
    return f'<nav class="{cls}" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


def breadcrumbs_ld(crumbs):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": abs_url(u)}
            for i, (n, u) in enumerate(crumbs)
        ],
    }


ORG_LD = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "@id": SITE_URL + "/#organization",
    "name": SITE_NAME,
    "url": SITE_URL + "/",
    "slogan": TAGLINE,
    "description": "An independent editorial publication about travel, culture and heritage in Morocco.",
    "logo": {"@type": "ImageObject", "url": SITE_URL + "/assets/icons/logo-512.png", "width": 512, "height": 512},
}
SITE_LD = {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "@id": SITE_URL + "/#website",
    "name": SITE_NAME,
    "url": SITE_URL + "/",
    "inLanguage": "en",
    "publisher": {"@id": SITE_URL + "/#organization"},
}


def page_hero(title, text, image, crumbs, kicker=None):
    k = f'<span class="kicker kicker--light">{esc(kicker)}</span>' if kicker else ""
    return (
        f'<header class="page-hero"><div class="hero-media">{img(image, "100vw", eager=True, alt="")}</div>'
        f'<div class="wrap page-hero-inner">{breadcrumbs_html(crumbs, light=True)}'
        f'<div>{k}<h1>{title}</h1><p>{text}</p></div></div><p class="hero-credit">{credit(image)}</p></header>'
    )


def header(current):
    links = []
    for key, label, url in NAV:
        cur = ' aria-current="page"' if key == current else ""
        links.append(f'<li><a href="{url}"{cur}>{label}</a></li>')
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="{SITE_NAME}, home"><img src="/assets/icons/logo.svg" width="289" height="64" alt="{SITE_NAME}"></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav"><span class="nav-toggle-bars" aria-hidden="true"><span></span><span></span><span></span></span>Menu</button>
    <nav class="site-nav" id="site-nav" aria-label="Main"><ul class="nav-list">{"".join(links)}</ul></nav>
  </div>
</header>"""


def footer():
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="/assets/icons/logo-light.svg" width="289" height="64" alt="{SITE_NAME}" loading="lazy">
        <p>{TAGLINE} An independent publication about Moroccan destinations, culture and practical travel.</p>
      </div>
      <div><h2>Explore</h2><ul>
        <li><a href="/destinations/">Destinations</a></li>
        <li><a href="/travel-guides/">Travel Guides</a></li>
        <li><a href="/culture/">Moroccan Culture</a></li>
        <li><a href="/things-to-do/">Things to Do</a></li>
        <li><a href="/travel-tips/">Travel Tips</a></li>
        <li><a href="/blog/">Blog</a></li>
      </ul></div>
      <div><h2>Destinations</h2><ul>
        {"".join(f'<li><a href="/destinations/{d["slug"]}/">{esc(d["name"])}</a></li>' for d in DESTINATIONS)}
      </ul></div>
      <div><h2>Publication</h2><ul>
        <li><a href="/about/">About</a></li>
        <li><a href="/contact/">Contact</a></li>
        <li><a href="/editorial-policy/">Editorial Policy</a></li>
        <li><a href="/privacy-policy/">Privacy Policy</a></li>
        <li><a href="/terms/">Terms of Use</a></li>
      </ul></div>
    </div>
    <div class="footer-bottom">
      <p class="mb-0">&copy; <span data-year>{BUILD_DATE[:4]}</span> {SITE_NAME}. All rights reserved. Photographs belong to their credited photographers.</p>
      <p class="mb-0"><a href="#main">Back to top</a></p>
    </div>
  </div>
</footer>"""


def relativize(doc, prefix):
    def fix_attr(m):
        attr, val = m.group(1), m.group(2)
        if attr in ("srcset", "imagesrcset"):
            parts = []
            for p in val.split(","):
                p = p.strip()
                parts.append(prefix + p[1:] if p.startswith("/") and not p.startswith("//") else p)
            return f'{attr}="{", ".join(parts)}"'
        if val.startswith("/") and not val.startswith("//"):
            return f'{attr}="{prefix}{val[1:]}"'
        return m.group(0)

    return re.sub(r'\b(href|src|srcset|imagesrcset)="([^"]*)"', fix_attr, doc)


def render(path, title, description, main, current=None, crumbs=None, ld=None,
           og_type="website", og_image="sahara-dunes-golden-hour", preload=None,
           article_meta=None, in_sitemap=True, lastmod=BUILD_DATE, robots="index, follow",
           out_name=None, lang="en"):
    depth = path.strip("/").count("/") + 1 if path.strip("/") else 0
    if out_name == "404.html":
        prefix = BASE_PATH
    else:
        prefix = "../" * depth if depth else "./"
    canonical = abs_url(path)
    full_title = title if title.endswith(SITE_NAME) else f"{title} | {SITE_NAME}"
    ld_blocks = [ORG_LD, SITE_LD] if path == "/" else [ORG_LD]
    if crumbs:
        ld_blocks.append(breadcrumbs_ld(crumbs))
    if ld:
        ld_blocks.extend(ld)
    ld_html = "\n".join(
        f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False, separators=(",", ":"))}</script>'
        for b in ld_blocks
    )
    ogi = abs_url(f"/assets/images/{og_image}-1600.webp")
    pre = ""
    if preload:
        pre = (f'<link rel="preload" as="image" href="/assets/images/{preload}-960.webp" '
               f'imagesrcset="{srcset(preload)}" imagesizes="100vw" fetchpriority="high">')
    art_meta = ""
    if article_meta:
        art_meta = "".join(f'<meta property="{k}" content="{esc(v)}">' for k, v in article_meta)
    doc = f"""<!DOCTYPE html>
<html lang="{lang}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#172B4D">
<link rel="icon" href="/assets/icons/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/playfair-display-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="/assets/css/style.min.css">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:locale" content="{LOCALES.get(lang, LOCALE)}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{ogi}">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="1067">
<meta property="og:image:alt" content="{esc(IMAGES[og_image]['alt'])}">
{art_meta}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{ogi}">
{ld_html}
</head>
<body>
{header(current)}
<main id="main" tabindex="-1">
{main}
</main>
{footer()}
<script src="/assets/js/main.min.js" defer></script>
</body>
</html>
"""
    doc = relativize(doc, prefix)
    # tidy blank lines
    doc = re.sub(r"\n\s*\n+", "\n", doc)
    if out_name:
        out = ROOT / out_name
    else:
        out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    if in_sitemap:
        SITEMAP.append((canonical, lastmod))


# ---------------------------------------------------------------- articles
def build_article(a):
    path = f"/articles/{a['slug']}/"
    body = re.sub(r"\{\{fig:([\w-]+)\|([^}]*)\}\}", lambda m: figure(m.group(1), m.group(2)), a["body"])
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t)}</a></li>' for i, t in heads)
    mins = reading_time(a)
    crumbs = [("Home", "/"), (a["category"] if a["category_url"] != "/things-to-do/" else "Things to Do", a["category_url"]), (a["title"], path)]
    # breadcrumb label: use section name
    section_names = {"/travel-guides/": "Travel Guides", "/culture/": "Culture", "/travel-tips/": "Travel Tips", "/things-to-do/": "Things to Do"}
    crumbs[1] = (section_names[a["category_url"]], a["category_url"])
    updated = ""
    if a.get("updated"):
        updated = f'<span>Updated <time datetime="{a["updated"]}">{fmt_date(a["updated"])}</time></span>'
    share_url = abs_url(path)
    from urllib.parse import quote
    q_url, q_title = quote(share_url, safe=""), quote(a["title"], safe="")
    share = f"""<div class="share" role="group" aria-label="Share this article">
<span class="share-label">Share</span>
<a href="https://www.facebook.com/sharer/sharer.php?u={q_url}" rel="noopener" target="_blank">Facebook</a>
<a href="https://twitter.com/intent/tweet?url={q_url}&amp;text={q_title}" rel="noopener" target="_blank">X</a>
<a href="https://www.linkedin.com/sharing/share-offsite/?url={q_url}" rel="noopener" target="_blank">LinkedIn</a>
<a href="https://api.whatsapp.com/send?text={q_title}%20{q_url}" rel="noopener" target="_blank">WhatsApp</a>
<a href="mailto:?subject={q_title}&amp;body={q_url}">{ICONS['mail']}Email</a>
<button type="button" data-copy-link="{share_url}" hidden>{ICONS['link']}<span>Copy link</span></button>
</div>"""
    ext_label, ext_url = a["external"]
    sources = (f'<section class="sources" aria-labelledby="sources-h"><h2 id="sources-h">Further reading</h2>'
               f'<p><a href="{ext_url}" rel="noopener" target="_blank">{esc(ext_label)}</a>. '
               f'Practical details such as opening hours, prices and entry rules change; please confirm them with official sources before you travel.</p></section>')
    related = "".join(article_card(ART[s], heading="h3") for s in a["related"])
    dest_links = " · ".join(
        f'<a href="/destinations/{d["slug"]}/">{esc(d["name"])}</a>' for d in DESTINATIONS if d["slug"] in a["destinations"]
    )
    dest_line = f'<p class="muted">Destinations in this guide: {dest_links}</p>' if dest_links else ""
    main = f"""<article>
<div class="wrap">
{breadcrumbs_html(crumbs)}
<header class="article-header">
<a class="kicker" href="{a['category_url']}">{esc(a['category'])}</a>
<h1>{esc(a['title'])}</h1>
<p class="lead">{esc(a['intro'])}</p>
<div class="article-meta">
<span>By <strong>{AUTHOR}</strong></span>
<span>Published <time datetime="{a['published']}">{fmt_date(a['published'])}</time></span>
{updated}
<span>{mins} min read</span>
</div>
</header>
<figure class="article-hero">{img(a['image'], '(max-width: 1240px) 100vw, 1200px', eager=True)}
<figcaption>{credit(a['image'])}</figcaption></figure>
<div class="article-layout">
<aside class="toc" aria-labelledby="toc-h"><h2 id="toc-h">In this guide</h2><ol>{toc}</ol></aside>
<div class="article-body">
<div class="key-answer">{a['key_answer']}</div>
<div class="prose">{body}
{sources}
</div>
{dest_line}
{share}
<div class="author-box"><img src="/assets/icons/mark.svg" width="54" height="54" alt="" loading="lazy"><div><strong>{AUTHOR}</strong><p>Our guides are researched and edited according to our <a href="/editorial-policy/">editorial policy</a>. Spotted something out of date? <a href="/contact/">Tell us</a>.</p></div></div>
</div>
</div>
</div>
</article>
<section class="section section--sand" aria-labelledby="related-h">
<div class="wrap">
<div class="section-head"><div><span class="kicker">Keep reading</span><h2 id="related-h">Related articles</h2></div><a class="text-link" href="/blog/">All articles</a></div>
<div class="grid grid-3">{related}</div>
</div>
</section>"""
    lang = a.get("lang", "en")
    if lang in LABELS:
        for en, tr in LABELS[lang]:
            assert en in main or en.startswith("<span>Updated"), en
            main = main.replace(en, tr)
        main = main.replace(f'<time datetime="{a["published"]}">{fmt_date(a["published"])}</time></span>',
                            f'<time datetime="{a["published"]}">{fmt_date(a["published"], lang)}</time></span>', 1)
    ld = [{
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": a["title"],
        "description": a["desc"],
        "image": [abs_url(f"/assets/images/{a['image']}-1600.webp")],
        "datePublished": a["published"],
        "dateModified": a.get("updated") or a["published"],
        "author": {"@type": "Organization", "name": AUTHOR, "url": abs_url("/about/")},
        "publisher": {"@id": SITE_URL + "/#organization"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": abs_url(path)},
        "articleSection": a["category"],
        "inLanguage": lang,
        "wordCount": word_count(a["body"]),
    }]
    meta = [("article:published_time", a["published"]), ("article:section", a["category"])]
    if a.get("updated"):
        meta.append(("article:modified_time", a["updated"]))
    render(path, a["seo_title"], a["desc"], main, current=None, crumbs=crumbs, ld=ld,
           og_type="article", og_image=a["image"], article_meta=meta, lastmod=a.get("updated") or a["published"],
           lang=lang)


# ---------------------------------------------------------------- home
def build_home():
    latest = sorted(ARTICLES, key=lambda a: a["published"], reverse=True)
    culture_tiles = [
        ("cuisine", "Moroccan Cuisine", "Tagines, couscous and mint tea", "moroccan-lamb-tagine"),
        ("architecture", "Architecture", "Riads, madrasas and zellige", "moroccan-madrasa-details"),
        ("traditions", "Traditions", "Hospitality, faith and festivals", "moroccan-tea-ceremony-tafilalet"),
        ("history", "History", "Dynasties, kasbahs and medinas", "kasbah-palm-grove"),
        ("crafts", "Arts and Crafts", "Ceramics, leather and carpets", "moroccan-ceramics-display"),
    ]
    tiles = "".join(
        f'<a class="tile" href="/culture/#{k}">{img(im, "(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 240px")}<span>{t}<small>{s}</small></span></a>'
        for k, t, s, im in culture_tiles
    )
    plan = [
        ("transportation", "transport", "Transportation", "Trains, coaches, taxis and driving between cities."),
        ("accommodation", "stay", "Accommodation", "Riads, hotels, kasbahs and desert camps explained."),
        ("budget", "budget", "Travel Budget", "Where the money goes and how to spend it well."),
        ("best-time", "season", "Best Time to Visit", "Seasons, Ramadan and regional weather."),
        ("practical-advice", "advice", "Practical Advice", "Money, connectivity, safety and etiquette."),
    ]
    plan_html = "".join(
        f'<a class="plan-item" href="/travel-tips/#{a}">{ICONS[i]}<strong>{t}</strong><span>{d}</span></a>'
        for a, i, t, d in plan
    )
    main = f"""<section class="hero" aria-labelledby="hero-h">
<div class="hero-media">{img("sahara-dunes-golden-hour", "100vw", eager=True)}</div>
<div class="wrap hero-content">
<span class="kicker kicker--light">{TAGLINE}</span>
<h1 id="hero-h">Discover Morocco Beyond the Ordinary</h1>
<p>Explore Morocco through practical travel guides, cultural discoveries, inspiring destinations and unforgettable local experiences.</p>
<div class="hero-actions"><a class="btn btn--primary" href="/destinations/">Explore Destinations</a><a class="btn btn--light" href="/travel-guides/">Read the guides</a></div>
</div>
<p class="hero-credit">{credit("sahara-dunes-golden-hour")}</p>
</section>

<section class="section" aria-labelledby="dest-h">
<div class="wrap">
<div class="section-head"><div><span class="kicker">Where to go</span><h2 id="dest-h">Popular destinations</h2><p>From imperial medinas to Saharan dunes, six places that shape most journeys through Morocco.</p></div><a class="text-link" href="/destinations/">All destinations</a></div>
<div class="grid grid-3">{"".join(dest_card(d) for d in DESTINATIONS)}</div>
</div>
</section>

<section class="section section--sand" aria-labelledby="latest-h">
<div class="wrap">
<div class="section-head"><div><span class="kicker">Fresh from the editors</span><h2 id="latest-h">Latest travel guides</h2><p>In-depth, practical guides written to help you plan with confidence.</p></div><a class="text-link" href="/blog/">View all articles</a></div>
<div class="grid grid-3">{"".join(article_card(a) for a in latest)}</div>
</div>
</section>

<section class="section" aria-labelledby="culture-h">
<div class="wrap">
<div class="section-head"><div><span class="kicker">Beyond the sights</span><h2 id="culture-h">Discover Moroccan culture</h2><p>The food, buildings, rituals and crafts that make Morocco unlike anywhere else.</p></div><a class="text-link" href="/culture/">Explore culture</a></div>
<div class="grid grid-5">{tiles}</div>
</div>
</section>

<section class="section section--sand" aria-labelledby="plan-h">
<div class="wrap">
<div class="section-head"><div><span class="kicker">Before you go</span><h2 id="plan-h">Travel planning essentials</h2><p>Clear answers to the questions every Morocco trip starts with.</p></div><a class="text-link" href="/articles/how-to-plan-a-trip-to-morocco/">Step-by-step planning guide</a></div>
<div class="plan-grid">{plan_html}</div>
</div>
</section>

<section class="section" aria-labelledby="about-h">
<div class="wrap split">
<div class="split-media">{img("morocco-valley-dusk", "(max-width: 860px) 100vw, 600px")}</div>
<div>
<span class="kicker">About the publication</span>
<h2 id="about-h">An independent guide to Morocco</h2>
<p class="lead">Morocco Digital Guides is an editorial publication dedicated to Moroccan travel, culture and heritage.</p>
<p>We write for curious travellers who want more than a list of sights: clear context, honest practical advice and respect for the places and people we cover.</p>
<ul class="values">
<li><strong>Useful first.</strong> Every guide answers real planning questions.</li>
<li><strong>Accurate and transparent.</strong> We check facts and point you to official sources.</li>
<li><strong>Independent.</strong> No paid placements disguised as recommendations.</li>
</ul>
<a class="btn btn--ghost" href="/about/">Read our story</a>
</div>
</div>
</section>

<section class="section section--navy" aria-labelledby="news-h">
<div class="wrap newsletter">
<div>
<span class="kicker kicker--light">Stay in touch</span>
<h2 id="news-h">A monthly letter from Morocco is on its way</h2>
<p>We are preparing a newsletter with new guides, seasonal tips and cultural stories. Sign-ups will open once it can be run properly, with clear consent and an easy way to unsubscribe. Until then, we do not collect e-mail addresses on this site.</p>
</div>
<div class="newsletter-box">
<p>In the meantime, browse our newest guides or send the editors a suggestion for a future story.</p>
<a class="btn btn--primary" href="/blog/">Latest articles</a><a class="btn btn--light" href="/contact/">Contact the editors</a>
</div>
</div>
</section>"""
    render("/", f"{SITE_NAME}: Morocco Travel Guides, Destinations & Culture",
           "Independent Morocco travel guides: destinations from Marrakech to the Sahara, Moroccan culture and food, things to do and practical tips to plan your trip.",
           main, current="home", preload="sahara-dunes-golden-hour")


# ---------------------------------------------------------------- listing pages
def listing_section(title, hid, articles, intro=None, kicker=None):
    k = f'<span class="kicker">{kicker}</span>' if kicker else ""
    p = f"<p>{intro}</p>" if intro else ""
    return (f'<section class="section" aria-labelledby="{hid}"><div class="wrap">'
            f'<div class="section-head"><div>{k}<h2 id="{hid}">{title}</h2>{p}</div></div>'
            f'<div class="grid grid-3">{"".join(article_card(a) for a in articles)}</div></div></section>')


def build_destinations_index():
    crumbs = [("Home", "/"), ("Destinations", "/destinations/")]
    rows = "".join(
        f'<tr><th scope="row"><a href="/destinations/{d["slug"]}/">{esc(d["name"])}</a></th><td>{esc(d["region"])}</td><td>{esc(d["facts"][1][1])}</td><td>{esc(d["facts"][2][1])}</td></tr>'
        for d in DESTINATIONS
    )
    main = f"""{page_hero("Moroccan destinations", "Imperial cities, a blue mountain town, Atlantic ports, high peaks and Saharan dunes: find the places that fit your journey.", "morocco-desert-town-aerial", crumbs, "Destinations")}
<section class="section" aria-labelledby="all-dest-h">
<div class="wrap">
<div class="section-head"><div><span class="kicker">Our destination guides</span><h2 id="all-dest-h">Where to go in Morocco</h2><p>Each guide brings together an introduction to the place, its highlights, practical planning notes and every article we have published about it.</p></div></div>
<div class="grid grid-3">{"".join(dest_card(d, "h3") for d in DESTINATIONS)}</div>
</div>
</section>
<section class="section section--sand" aria-labelledby="glance-h">
<div class="wrap narrow">
<span class="kicker">Compare</span>
<h2 id="glance-h">Destinations at a glance</h2>
<div class="table-wrap"><table>
<thead><tr><th scope="col">Destination</th><th scope="col">Region</th><th scope="col">Best for</th><th scope="col">Best time</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p>Not sure how to combine them? Our guide to the <a href="/articles/best-places-to-visit-in-morocco/">best places to visit in Morocco for first-time travellers</a> includes sample routes of 7, 10 and 14 days.</p>
</div>
</section>"""
    render("/destinations/", "Morocco Destinations: Cities, Mountains, Coast & Desert",
           "Explore Morocco's top destinations: Marrakech, Fes, Chefchaouen, the Sahara Desert, Essaouira and the Atlas Mountains, with highlights and planning tips.",
           main, current="destinations", crumbs=crumbs, og_image="morocco-desert-town-aerial", preload="morocco-desert-town-aerial",
           ld=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Morocco destinations", "url": abs_url("/destinations/")}])


def build_destination(d):
    path = f"/destinations/{d['slug']}/"
    crumbs = [("Home", "/"), ("Destinations", "/destinations/"), (d["name"], path)]
    rel = [a for a in ARTICLES if d["slug"] in a["destinations"]]
    rel.sort(key=lambda a: (0 if a["destinations"] == [d["slug"]] else 1, a["published"]))
    facts = "".join(f"<li><span>{esc(k)}</span><strong>{esc(v)}</strong></li>" for k, v in d["facts"])
    highlights = "".join(f"<li><strong>{esc(h)}</strong> {t}</li>" for h, t in d["highlights"])
    idx = [o["slug"] for o in DESTINATIONS].index(d["slug"])
    others = [DESTINATIONS[(idx + k) % len(DESTINATIONS)] for k in (1, 2, 3)]
    plan_links = "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for t, u in d["plan_links"])
    main = f"""{page_hero(esc(d["name"]), esc(d["tagline"]), d["hero_image"], crumbs, d["region"])}
<section class="section" aria-labelledby="intro-h">
<div class="wrap two-col">
<div class="prose">
<h2 id="intro-h">{esc(d["intro_title"])}</h2>
{d["intro"]}
<h2 id="highlights-h">Highlights</h2>
<ul class="values">{highlights}</ul>
</div>
<aside class="aside-box" aria-labelledby="plan-{d['slug']}">
<h2 id="plan-{d['slug']}">Plan your visit</h2>
<ul>{plan_links}</ul>
</aside>
</div>
<div class="wrap"><ul class="facts" aria-label="Key facts about {esc(d['name'])}">{facts}</ul></div>
</section>
<section class="section section--sand" aria-labelledby="dest-articles-h">
<div class="wrap">
<div class="section-head"><div><span class="kicker">Read before you go</span><h2 id="dest-articles-h">Guides about {esc(d["name"])}</h2><p>Every article we have published that covers {esc(d["name"])}.</p></div><a class="text-link" href="/blog/">All articles</a></div>
<div class="grid grid-3">{"".join(article_card(a) for a in rel)}</div>
</div>
</section>
<section class="section" aria-labelledby="more-dest-h">
<div class="wrap">
<div class="section-head"><div><span class="kicker">Continue your route</span><h2 id="more-dest-h">More destinations</h2></div><a class="text-link" href="/destinations/">All destinations</a></div>
<div class="grid grid-3">{"".join(dest_card(o) for o in others)}</div>
</div>
</section>"""
    render(path, d["seo_title"], d["seo_desc"], main, current="destinations", crumbs=crumbs,
           og_image=d["hero_image"], preload=d["hero_image"],
           ld=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": d["seo_title"], "url": abs_url(path),
                "about": {"@type": "Place", "name": d["place_name"]}}])


def build_travel_guides():
    crumbs = [("Home", "/"), ("Travel Guides", "/travel-guides/")]
    by = lambda *slugs: [ART[s] for s in slugs]
    main = f"""{page_hero("Morocco travel guides", "Detailed destination guides, itineraries and desert advice, researched to help you plan a better trip.", "morocco-desert-dirt-road", crumbs, "Travel Guides")}
<div class="wrap page-intro narrow">
<p class="lead">Our travel guides go deep on a single place or question. Each one starts with a short answer, then covers sights, logistics, timing and the details that make a trip smoother.</p>
<nav class="filters" aria-label="Guide categories"><a href="#destination-guides">Destination guides</a><a href="#itineraries">Itineraries</a><a href="#desert">Desert travel</a><a href="#planning">Trip planning</a><a href="/blog/">All articles</a></nav>
</div>
<section class="section" aria-labelledby="featured-guide-h" style="padding-bottom:0">
<div class="wrap"><h2 id="featured-guide-h" class="sr-only">Featured guide</h2>{article_card(ART["best-places-to-visit-in-morocco"], featured=True)}</div>
</section>
{listing_section("Destination guides", "destination-guides", by("marrakech-travel-guide", "fes-medina-guide"), "City guides covering sights, neighbourhoods, food and practical tips.", "Cities")}
<section class="section section--sand" aria-labelledby="itineraries"><div class="wrap two-col">
<div><span class="kicker">Routes</span><h2 id="itineraries">Itineraries</h2><p>Planning a first trip? Start with our selection of the <a href="/articles/best-places-to-visit-in-morocco/">best places to visit in Morocco</a>, with sample routes for one and two weeks, then go deeper with each destination guide.</p>
<h2 id="desert">Desert travel</h2><p>Merzouga, Erg Chigaga or Zagora? Our <a href="/articles/sahara-desert-morocco-guide/">Sahara guide</a> compares the options, explains travel times from Marrakech and Fes and covers camps, seasons and packing.</p></div>
<div>{article_card(ART["sahara-desert-morocco-guide"])}</div>
</div></section>
{listing_section("Trip planning", "planning", by("how-to-plan-a-trip-to-morocco", "moroccan-culture-traditions-food", "best-places-to-visit-in-morocco"), "The practical and cultural essentials to sort out before you travel.", "Before you go")}
<section class="section section--sand" aria-labelledby="by-dest-h"><div class="wrap">
<div class="section-head"><div><span class="kicker">Browse by place</span><h2 id="by-dest-h">Guides by destination</h2></div></div>
<div class="grid grid-3">{"".join(dest_card(d) for d in DESTINATIONS)}</div></div></section>"""
    render("/travel-guides/", "Morocco Travel Guides & Itineraries",
           "In-depth Morocco travel guides: Marrakech and Fes city guides, Sahara desert advice, first-time itineraries and step-by-step trip planning.",
           main, current="travel-guides", crumbs=crumbs, og_image="morocco-desert-dirt-road", preload="morocco-desert-dirt-road",
           ld=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Morocco travel guides", "url": abs_url("/travel-guides/")}])


def build_blog():
    crumbs = [("Home", "/"), ("Blog", "/blog/")]
    latest = sorted(ARTICLES, key=lambda a: a["published"], reverse=True)
    main = f"""{page_hero("The Morocco Digital Guides blog", "Every article we publish, newest first: destination guides, culture, desert travel and practical tips.", "marrakech-night-market-dusk", crumbs, "Blog")}
<section class="section" aria-labelledby="blog-h">
<div class="wrap">
<h2 id="blog-h" class="sr-only">All articles</h2>
<nav class="filters" aria-label="Browse by section"><a href="/blog/" aria-current="page">All articles</a><a href="/travel-guides/">Travel guides</a><a href="/culture/">Culture</a><a href="/things-to-do/">Things to do</a><a href="/travel-tips/">Travel tips</a></nav>
<div class="stack">{article_card(latest[0], heading="h3", featured=True)}</div>
<div class="grid grid-3" style="margin-top:2rem">{"".join(article_card(a) for a in latest[1:])}</div>
</div>
</section>"""
    render("/blog/", "Morocco Travel Blog: Latest Articles",
           "The latest articles from Morocco Digital Guides: city guides, desert travel, Moroccan culture and food, itineraries and practical travel tips.",
           main, current=None, crumbs=crumbs, og_image="marrakech-night-market-dusk", preload="marrakech-night-market-dusk",
           ld=[{"@context": "https://schema.org", "@type": "Blog", "name": f"{SITE_NAME} blog", "url": abs_url("/blog/"),
                "publisher": {"@id": SITE_URL + "/#organization"},
                "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": abs_url(f"/articles/{a['slug']}/"), "datePublished": a["published"]} for a in latest]}])


def build_simple(path, key, data):
    """Pages defined in pages.py return a dict with title, desc, hero, main etc."""
    crumbs = [("Home", "/"), (data["crumb"], path)]
    if data.get("hero_image"):
        top = page_hero(data["h1"], data["hero_text"], data["hero_image"], crumbs, data.get("kicker"))
        preload = data["hero_image"]
    else:
        top = (f'<header class="simple-hero"><div class="wrap">{breadcrumbs_html(crumbs)}'
               f'<h1>{data["h1"]}</h1><p class="lead mb-0">{data["hero_text"]}</p></div></header>')
        preload = None
    main = top + data["main"]
    render(path, data["title"], data["desc"], main, current=key, crumbs=crumbs,
           og_image=data.get("og_image", data.get("hero_image") or "sahara-dunes-golden-hour"), preload=preload,
           ld=data.get("ld"))


def build_404():
    main = f"""<section class="notfound"><div class="wrap narrow">
<p class="big" aria-hidden="true">404</p>
<h1>This page has wandered off into the dunes</h1>
<p class="lead">The page you were looking for doesn't exist or has moved. These links will get you back on the road.</p>
<div class="hero-actions" style="margin:1.6rem 0 2.4rem"><a class="btn btn--primary" href="/">Back to the homepage</a><a class="btn btn--ghost" href="/destinations/">Browse destinations</a></div>
<ul class="values"><li><a href="/travel-guides/">Travel guides</a></li><li><a href="/culture/">Moroccan culture</a></li><li><a href="/travel-tips/">Travel tips</a></li><li><a href="/blog/">All articles</a></li></ul>
</div></section>"""
    render("/404.html", "Page not found", "The page you were looking for could not be found.", main,
           in_sitemap=False, robots="noindex, follow", out_name="404.html")


# ---------------------------------------------------------------- assets
def build_assets():
    (ROOT / "assets" / "css").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets" / "js").mkdir(parents=True, exist_ok=True)
    esb = Path("/home/claude/tools/node_modules/.bin/esbuild")
    cmd = str(esb) if esb.exists() else "npx esbuild"
    for src, out in [(TOOLS / "src" / "style.css", ROOT / "assets" / "css" / "style.min.css"),
                     (TOOLS / "src" / "main.js", ROOT / "assets" / "js" / "main.min.js")]:
        try:
            subprocess.run(f'{cmd} "{src}" --minify --outfile="{out}" --log-level=warning', shell=True, check=True)
        except Exception:
            shutil.copy(src, out)  # fall back to the unminified file


def build_meta_files():
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, mod in SITEMAP:
        lines.append(f"  <url><loc>{loc}</loc><lastmod>{mod}</lastmod></url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /tools/\nDisallow: /scripts/\n\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")


def main():
    build_assets()
    build_home()
    build_destinations_index()
    for d in DESTINATIONS:
        build_destination(d)
    build_travel_guides()
    build_simple("/culture/", "culture", page_culture(ART, article_card, img, credit, figure))
    build_simple("/things-to-do/", "things-to-do", page_things(ART, article_card, img, credit, figure))
    build_simple("/travel-tips/", "travel-tips", page_tips(ART, article_card, img, credit, figure))
    build_blog()
    for a in ARTICLES:
        build_article(a)
    build_simple("/about/", "about", page_about(ART, article_card, img, credit, figure))
    build_simple("/contact/", None, page_contact(CONTACT_EMAIL))
    build_simple("/editorial-policy/", None, page_editorial(CONTACT_EMAIL))
    build_simple("/privacy-policy/", None, page_privacy(CONTACT_EMAIL, BUILD_DATE))
    build_simple("/terms/", None, page_terms(CONTACT_EMAIL, BUILD_DATE))
    build_404()
    build_meta_files()
    print(f"Built {len(SITEMAP)} indexable pages + 404.")


if __name__ == "__main__":
    main()
