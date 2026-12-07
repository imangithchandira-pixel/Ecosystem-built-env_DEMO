# Eco-Sensitive Built Environment — Sri Lanka

The website for **A Framework for an Eco-Sensitive Built Environment in Sri Lanka**: nine fundamentals and their principles for architects and allied professionals, by the Wildlife and Nature Protection Society (WNPS), the Sri Lanka Institute of Architects (SLIA) and Neem Team.

**Live site:** <https://ecosystem-built-env-demo.vercel.app>

## Run it locally

Requires Node.js 22.23.4 or newer.

```bash
npm install
npm run dev       # preview at http://localhost:4321
npm run build     # build the site into dist/
```

## Edit the content

| To change | Edit |
|---|---|
| A fundamental's text, principles, captions or photos | `src/content/fundamentals/NN-*.json` (one file per fundamental) |
| News | `src/content/news/NN-*.json` (one file per item; the highest number shows first, and the newest three also appear on the home page) |
| The home, framework, toolkit, news or 404 page | `src/pages/*.astro` |
| Colours, fonts, layout | `src/styles/global.css` |
| Add a photo | Put it in `src/assets/img/` and use its file name in the JSON or page |

A news item looks like this (`date` and `image` and `link` can be left out):

```json
{
  "date": "2027-02",
  "kicker": "Event",
  "title": "Headline",
  "text": "One or two sentences.",
  "image": "forum-1.jpg",
  "link": { "href": "/framework#forum", "label": "Read more" }
}
```

Each gallery row in a fundamental's JSON (`blocks[].rows`) is one line of photos shown side by side. If a photo is missing or a field is mistyped, the build stops with an error that names it, so a broken page never goes live.

## Publish

Every push to `main` builds and publishes the site on Vercel automatically. Pull requests get their own preview link.

## Credits

Framework and content: Wildlife and Nature Protection Society, Sri Lanka Institute of Architects and Neem Team. "The Birds' Palace" by Studio Ossidiana. Water gardens in Sigiriya by Channa Daswatte (via Architectural Digest India). Eco-Bridge, Singapore (via Mongabay).
