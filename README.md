# Eco-Sensitive Built Environment — Sri Lanka

A fast static website for **A Framework for an Eco-Sensitive Built Environment in Sri Lanka**: nine fundamentals and their principles for architects and allied professionals, by the Wildlife and Nature Protection Society (WNPS), the Sri Lanka Institute of Architects (SLIA) and Neem Team.

The layout follows the language of [franklinazzi.fr](https://franklinazzi.fr/) — a giant spaced uppercase masthead, category tabs, a 3-column image index and quiet project pages — in a green theme built from Pantone shades.

![Home page](docs/screenshots/desktop-home.jpg)

## Pages

| Page | What it holds |
|---|---|
| `/` (index) | Framework statement, partner logos, filterable image index (Selection · Fundamentals · Framework · Toolkit) |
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

All photographs and drawings were extracted from the forum presentation at their **native embedded resolution**. Galleries are laid out so no image is ever shown wider than its source pixels, and every image opens full-size in a lightbox (arrow keys or swipe to move, Esc or swipe down to close). The lightbox always shows the untouched original.

At build time Astro makes **AVIF** copies at 480 / 800 / 1200 px and at full size, so browsers download the smallest file that is sharp on their screen. Older browsers get resized JPEG/PNG copies instead. Compared with the previous JPEG-only site, pages are about a third lighter.

The nine badges are the originals from the presentation. Pantone-green recolours are kept alongside them (`src/assets/img/badges/*-green.png`); set `GREEN_BADGES = true` in `src/lib/images.ts` to use them.

## Built with Astro

The site is built with [Astro](https://astro.build). It is a static site: the browser gets plain HTML and CSS, plus one small script for the index filters and the lightbox. The Archivo font is served from this site, not from Google Fonts.

Requires Node.js 22.23.4 or newer.

```bash
npm install
npm run dev       # live preview at http://localhost:4321
npm run build     # builds the site into dist/
npm run preview   # serves the built dist/ folder
```

### Editing content

| To change | Edit |
|---|---|
| A fundamental's text, principles, captions or galleries | `src/content/fundamentals/NN-*.json` (one file per fundamental) |
| The home, framework, toolkit or 404 page | `src/pages/*.astro` |
| Colours, type, layout | `src/styles/global.css` |
| Add an image | Put it in `src/assets/img/` and use its file name in the JSON or page |

Each gallery row in a fundamental's JSON (`blocks[].rows`) is one line of images shown at equal height. A missing image or a mistyped field stops the build with an error that names it, so a broken page is never deployed.

## Deploy on Vercel

The site is deployed on Vercel at <https://ecosystem-built-env-demo.vercel.app>. Every push to `main` builds and deploys to production, and every pull request gets its own preview URL.

`vercel.json` sets the framework (Astro), the build command (`npm run build`) and the output folder (`dist`). It also sets:

- **Security headers** on every page, including a Content Security Policy that only allows files from this site. Add any new third-party script, font or embed there, or the browser will block it.
- **Caching:** everything in `/_astro/` (CSS, JavaScript, fonts, images) has a content hash in its file name, so it is cached for a year.

`src/pages/404.astro` is served for any missing path.

## Structure

```text
astro.config.mjs          # Astro settings (keeps the .html page URLs, link prefetching)
vercel.json               # Vercel: build, output folder, headers, caching
public/favicon.png
src/
├── content/fundamentals/ # one JSON file per fundamental
├── content.config.ts     # the shape of those JSON files (checked at build time)
├── pages/                # index, framework, toolkit, fundamental-[n], 404
├── layouts/Base.astro    # <head>, masthead, footer, font, script
├── components/           # Img (AVIF + fallback), Fig, Row (justified gallery), Card, Masthead
├── lib/                  # image lookup and settings, fundamentals loader
├── styles/global.css     # palette, layout, responsive rules
├── scripts/site.js       # index filters + lightbox
└── assets/img/           # images at native PDF resolution, badges/
docs/screenshots/         # screenshots used in this README
```

## Credits

Framework and content: Wildlife and Nature Protection Society, Sri Lanka Institute of Architects and Neem Team. "The Birds' Palace" by Studio Ossidiana. Water gardens in Sigiriya by Channa Daswatte (via Architectural Digest India). Eco-Bridge, Singapore (via Mongabay).
