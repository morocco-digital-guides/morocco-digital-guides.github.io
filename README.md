# Morocco Digital Guides

*Explore Morocco. Discover More.*

An independent editorial travel publication about Morocco, built as a fast, static website for **GitHub Pages**. It uses HTML5, CSS3 and a few lines of vanilla JavaScript, with no frameworks, no cookies and no trackers.

---

## Contents

1. [What's in the project](#whats-in-the-project)
2. [Before you publish: three settings](#before-you-publish-three-settings)
3. [Download the photographs from Pexels](#download-the-photographs-from-pexels)
4. [Preview the site locally](#preview-the-site-locally)
5. [Create the GitHub repository](#create-the-github-repository)
6. [Upload or push the website](#upload-or-push-the-website)
7. [Configure GitHub Pages and choose the branch](#configure-github-pages-and-choose-the-branch)
8. [Publish and check the website](#publish-and-check-the-website)
9. [Connect a custom domain later](#connect-a-custom-domain-later)
10. [Update content and publish new articles](#update-content-and-publish-new-articles)
11. [SEO checklist after launch](#seo-checklist-after-launch)
12. [Credits and licences](#credits-and-licences)

---

## What's in the project

```
/
├── index.html                 Homepage
├── about/  contact/  blog/    Main pages (each folder holds an index.html)
├── destinations/              Destinations index + 6 archives (marrakech, fes, chefchaouen,
│                              sahara-desert, essaouira, atlas-mountains)
├── travel-guides/  culture/  things-to-do/  travel-tips/
├── articles/                  6 articles, one folder each
├── editorial-policy/  privacy-policy/  terms/
├── 404.html                   Custom "page not found"
├── sitemap.xml  robots.txt  favicon.ico  .nojekyll
├── assets/
│   ├── css/style.min.css      Minified stylesheet
│   ├── js/main.min.js         Minified script (mobile menu, copy link, TOC highlight, contact form)
│   ├── fonts/                 Self-hosted Inter and Playfair Display (WOFF2)
│   ├── icons/                 SVG logo (dark + light), favicon, touch icon
│   └── images/                WebP photographs at 480 / 960 / 1600 (and 2400 for heroes) px
├── scripts/fetch-images.py    Downloads the Pexels photos and builds the WebP files
├── tools/                     Site generator and editable content (not needed by visitors)
│   ├── build.py               Builds every page, the sitemap and robots.txt
│   ├── articles.py            The six articles
│   ├── pages.py               Destination archives and static pages
│   ├── images.json            Every photo: Pexels ID, photographer, alt text
│   ├── src/style.css, main.js Unminified CSS and JavaScript sources
│   └── make_logo.py, make_placeholders.py
├── IMAGE-CREDITS.md           Photographer and original Pexels URL for every image
└── README.md
```

Every page has a unique title, meta description, canonical URL, Open Graph and Twitter Card tags, and JSON-LD structured data (Organization, WebSite, BreadcrumbList, BlogPosting / CollectionPage). Images use `srcset`, `width`/`height` attributes and lazy loading below the fold. Internal links are relative, so the site also works in a sub-folder.

---

## Before you publish: three settings

Open `tools/build.py` and edit the lines at the top:

```python
SITE_URL = "https://morocco-digital-guides.github.io"   # your real address, no trailing slash
BASE_PATH = "/"                           # "/" for morocco-digital-guides.github.io, "/REPO/" for a project site
CONTACT_EMAIL = "YOUR-EMAIL@example.com"  # the address readers should write to
```

- **User site** (recommended): repository named `morocco-digital-guides.github.io` → `SITE_URL = "https://morocco-digital-guides.github.io"`, `BASE_PATH = "/"`.
- **Project site**: repository named, for example, `morocco-digital-guides` → `SITE_URL = "https://morocco-digital-guides.github.io/morocco-digital-guides"`, `BASE_PATH = "/morocco-digital-guides/"`.
- **Custom domain**: `SITE_URL = "https://www.yourdomain.com"`, `BASE_PATH = "/"`.

Then rebuild (Python 3.8+ required; no extra packages needed for the build):

```bash
python3 tools/build.py
```

This regenerates all pages, canonical URLs, `sitemap.xml` and `robots.txt`.

> The minifier step uses `esbuild` if available (`npm install esbuild` in the project or globally). Without it, the build copies the unminified CSS/JS instead, so the site still works.

---

## Download the photographs from Pexels

The 44 photographs were selected on Pexels and are listed in `tools/images.json` (and in `IMAGE-CREDITS.md`). Until they are downloaded, the site shows clearly labelled placeholders with the same file names and sizes.

```bash
python3 -m pip install pillow
python3 scripts/fetch-images.py
```

The script downloads each photo from the official Pexels image CDN (`images.pexels.com`), crops it to 3:2, writes WebP files at 480, 960, 1600 px (plus 2400 px for hero images) into `assets/images/`, regenerates `IMAGE-CREDITS.md` and verifies every file. To use the official Pexels API instead, set your own key first: `export PEXELS_API_KEY=...`.

Check the status at any time:

```bash
python3 scripts/fetch-images.py --check
```

Pexels photos are free to use under the [Pexels License](https://www.pexels.com/license/); attribution is not required, but this site credits every photographer anyway.

---

## Preview the site locally

Because the site uses folder URLs (`/about/`), preview it with a small local server rather than opening files directly:

```bash
python3 -m http.server 8000
```

Then visit <http://localhost:8000>.

---

## Create the GitHub repository

1. Sign in at [github.com](https://github.com) and click **New repository** (the **+** menu, top right).
2. **Repository name**:
   - `morocco-digital-guides.github.io` for a site at `https://morocco-digital-guides.github.io/`, or
   - any name, such as `morocco-digital-guides`, for a project site at `https://morocco-digital-guides.github.io/morocco-digital-guides/`.
3. Set it to **Public** (GitHub Pages on private repositories requires a paid plan).
4. Do **not** add a README, .gitignore or licence (the project already has a README).
5. Click **Create repository**.

---

## Upload or push the website

### Option A: with Git (recommended)

From the project folder:

```bash
git init
git add .
git commit -m "Launch Morocco Digital Guides"
git branch -M main
git remote add origin https://github.com/morocco-digital-guides/morocco-digital-guides.github.io.git
git push -u origin main
```

### Option B: in the browser

1. Open your new repository and click **uploading an existing file**.
2. Drag the **contents** of the project folder (not the folder itself) into the page. Make sure the hidden `.nojekyll` file is included; if your system hides it, create an empty file with that name in the repository via **Add file → Create new file**.
3. Click **Commit changes**.

Uploads through the browser are limited to 100 files at a time, so you may need to upload in several batches (for example `assets/images` separately). Git is easier for a site of this size.

---

## Configure GitHub Pages and choose the branch

1. In the repository, go to **Settings → Pages**.
2. Under **Build and deployment → Source**, choose **Deploy from a branch**.
3. Under **Branch**, select **main** and the folder **/ (root)**, then click **Save**.

The `.nojekyll` file tells GitHub Pages to serve the files as they are, without running Jekyll.

---

## Publish and check the website

After saving, GitHub builds the site, usually within a minute or two. The address appears at the top of **Settings → Pages** ("Your site is live at …"). You can follow progress under the **Actions** tab.

Then check:

- the homepage, a destination page and an article load with photos;
- `https://…/sitemap.xml` and `https://…/robots.txt` show your real address;
- a made-up address (for example `/not-a-page/`) shows the custom 404 page.

---

## Connect a custom domain later

1. Buy a domain from any registrar.
2. In **Settings → Pages → Custom domain**, enter it (for example `www.yourdomain.com`) and click **Save**. GitHub adds a `CNAME` file to the repository; keep it.
3. At your registrar, add DNS records:
   - for `www`: a **CNAME** record pointing to `morocco-digital-guides.github.io`;
   - for the root domain (`yourdomain.com`): four **A** records pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153` (and optionally the matching AAAA records listed in GitHub's documentation).
4. Wait for DNS to propagate (minutes to a few hours), then tick **Enforce HTTPS**.
5. Set `SITE_URL = "https://www.yourdomain.com"` and `BASE_PATH = "/"` in `tools/build.py`, run `python3 tools/build.py`, and push the changes so canonicals and the sitemap use the new domain.

For extra safety, verify your domain in GitHub (**Settings → Pages → Verified domains** in your account settings). See GitHub's guide: <https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site>.

---

## Update content and publish new articles

All content lives in Python files in `tools/`; the HTML is generated from them.

### Add an article

1. **Choose photos** on Pexels and add each one to `tools/images.json`:
   ```json
   {"name": "rabat-kasbah-udayas", "id": 1234567, "slug": "the-photo-slug-from-the-pexels-url",
    "photographer": "Name as shown on Pexels", "hero": false,
    "alt": "Accurate description of what the photo shows"}
   ```
   The `id` and `slug` come from the photo address: `https://www.pexels.com/photo/<slug>-<id>/`. Set `"hero": true` for large banner images.
2. **Download them**: `python3 scripts/fetch-images.py`.
3. **Write the article** in `tools/articles.py` by copying an existing `dict(...)` block and changing:
   `slug`, `title`, `seo_title` (≈50–60 characters), `desc` (≈140–160 characters), `category` and `category_url`, `image`, `published` (and `updated` when you revise it), `destinations` (which archive pages list it), `intro`, `key_answer`, `body`, `related` (three other slugs) and `external` (one trustworthy source).
   - Give every `<h2>` an `id`; the table of contents is built from them.
   - Insert a photo with `{{fig:image-name|Your caption.}}`; the credit is added automatically.
   - Write internal links as root paths, such as `/destinations/fes/`; the build makes them relative.
4. **Build**: `python3 tools/build.py`. The article appears on the homepage, the blog, the relevant destination pages and in `sitemap.xml`.
5. **Preview** locally, then publish:
   ```bash
   git add .
   git commit -m "Add article: <title>"
   git push
   ```
   GitHub Pages redeploys automatically.

### Edit a page

Destination archives and static pages (Culture, Things to Do, Travel Tips, About, Contact, policies) are in `tools/pages.py`; the homepage, listings and templates are in `tools/build.py`; styles are in `tools/src/style.css`. Rebuild after every change.

### Change the logo

Edit `tools/make_logo.py` and run `python3 -m pip install fonttools brotli && python3 tools/make_logo.py`.

---

## SEO checklist after launch

- Add the site to [Google Search Console](https://search.google.com/search-console) and submit `sitemap.xml`.
- Add it to [Bing Webmaster Tools](https://www.bing.com/webmasters).
- Test a page with the [Rich Results Test](https://search.google.com/test/rich-results) and [PageSpeed Insights](https://pagespeed.web.dev/).
- Review the Privacy Policy, Terms and Editorial Policy so they match how you actually run the site (for example, if you add analytics or a newsletter).

---

## Credits and licences

- **Photographs**: Pexels contributors, used under the Pexels License. See `IMAGE-CREDITS.md`.
- **Fonts**: Inter and Playfair Display, SIL Open Font License 1.1 (licence files in `assets/fonts/`), self-hosted via the Fontsource packages.
- **Text, logo and code**: © Morocco Digital Guides.
