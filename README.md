# Eco-Sensitive Built Environment — Sri Lanka

A static website for **A Framework for an Eco-Sensitive Built Environment in Sri Lanka**: nine fundamentals and their principles for architects and allied professionals, by the Wildlife and Nature Protection Society (WNPS), the Sri Lanka Institute of Architects (SLIA) and Neem Team.

The layout follows the language of [franklinazzi.fr](https://franklinazzi.fr/) — a giant spaced uppercase masthead, category tabs, a 3-column image index and quiet project pages — in a green theme built from Pantone shades.

![Home page](docs/screenshots/desktop-home.jpg)

## Pages

| Page | What it holds |
|---|---|
| `index.html` | Framework statement, partner logos, filterable image index (Selection · Fundamentals · Framework · Toolkit) |
| `fundamental-01.html` … `fundamental-09.html` | One page per fundamental: badge, statement, principles, captioned galleries, "In practice" note, links to the other fundamentals |
| `framework.html` | Empty the cup, why it matters, how the framework was developed, the guidebook, display panel and public forum, the nine badges |
| `toolkit.html` | Implementation tasks and dates, the framework process, standard documents, design approach, way forward |

<p>
  <img src="docs/screenshots/desktop-fundamental.jpg" alt="Fundamental 01 page on desktop" width="62%">
  <img src="docs/screenshots/mobile-fundamental.jpg" alt="Fundamental 01 page on a phone" width="22%">
</p>

## Palette

| Token | Pantone | Hex | Used for |
|---|---|---|---|
| `--forest` | 3435 C | `#154734` | Text, masthead |
| `--emerald` | 349 C | `#046A38` | Links, active states |
| `--jade` | 3298 C | `#007A53` | Secondary accent |
| `--leaf` | 7741 C | `#44883E` | Highlights, numbering |
| `--greenery` | 15-0343 Greenery | `#88B04B` | "Completed" states |
| `--sage` | 7494 C | `#9CAF88` | Large quiet type |
| `--mist` | 7485 C | `#D0DEBB` | Tints, image placeholders |
| `--paper` | tint of 7485 C | `#F4F6EF` | Page background |

Hex values are screen approximations of the Pantone references.

## Images

All photographs and drawings were extracted from the forum presentation at their **native embedded resolution** (no re-compression). Galleries are laid out so no image is ever shown wider than its source pixels, and every image opens full-size in a lightbox (arrow keys or swipe to move, Esc or swipe down to close).

Phones and tablets get lighter copies through `srcset` (480 / 800 / 1200 px, in `site/assets/img/w/`); the originals stay the largest candidate and are what the lightbox shows.

The nine badges are the originals from the presentation. Pantone-green recolours are kept alongside them (`site/assets/img/badges/*-green.png`); set `GREEN_BADGES = True` in `build_site.py` to use them.

## Build

The pages are generated from the content in `build_site.py` (Python 3 + Pillow):

```bash
pip install pillow
python build_site.py
```

This rewrites the HTML in `site/` and creates any missing responsive image copies. Edit text, captions or gallery groupings in `build_site.py`, not in the generated HTML.

## Preview

```bash
python -m http.server 8765 --directory site
```

Then open <http://localhost:8765>. The `site/` folder is fully static, so it can be hosted as-is.

## Deploy on Vercel

The repo is ready for Vercel. `vercel.json` tells Vercel to serve the committed `site/` folder, with no install or build step.

1. In Vercel, choose **Add New → Project** and import this GitHub repository.
2. Leave **Framework Preset** as **Other** and **Root Directory** as `./`. `vercel.json` already sets the output directory to `site`, with no install or build command.
3. Click **Deploy**. Every push to `main` deploys to production, and every pull request gets a preview URL.

Vercel does not run Python. After you edit content, run `python build_site.py` locally and commit the regenerated `site/` files with your change.

`vercel.json` also sets:

- **Security headers** on every page, including a Content Security Policy that allows only this site and Google Fonts. Add any new third-party script, font or embed there, or the browser will block it.
- **Caching:** `style.css` and `site.js` are cached for a year, because their URLs change whenever their contents change. Images are cached for a week.
- **404:** `site/404.html` is served for any missing path.

## Structure

```text
build_site.py            # content + page generator
vercel.json              # Vercel hosting: output dir, headers, caching
site/
├── index.html           # generated pages
├── framework.html
├── toolkit.html
├── fundamental-0N.html
├── 404.html             # served for missing paths
└── assets/
    ├── style.css        # layout, palette, responsive rules
    ├── site.js          # index filters + lightbox
    └── img/
        ├── *.jpg|png    # images at native PDF resolution
        ├── badges/      # nine badges (original + green)
        └── w/           # 480/800/1200 px copies for smaller screens
docs/screenshots/        # screenshots used in this README
```

## Credits

Framework and content: Wildlife and Nature Protection Society, Sri Lanka Institute of Architects and Neem Team. "The Birds' Palace" by Studio Ossidiana. Water gardens in Sigiriya by Channa Daswatte (via Architectural Digest India). Eco-Bridge, Singapore (via Mongabay).
