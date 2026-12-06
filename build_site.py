"""Builds the static site in ./site from the content below.

Run:  python build_site.py
Images live in site/assets/img (extracted at native resolution from the forum PDF).
Gallery rows are capped so no image is ever shown wider than its source pixels.
"""
import hashlib
import re
from html import escape as e
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).parent / "site"
IMG = ROOT / "assets" / "img"
GREEN_BADGES = False  # True = Pantone-green recolour; False = original PDF colours
YEAR = "2026"


def size(f):
    with Image.open(IMG / f) as im:
        return im.size


def asset_v(name):
    """Cache-busting version from the file's content, so rebuilds are reproducible."""
    return hashlib.sha1((ROOT / "assets" / name).read_bytes()).hexdigest()[:8]


def badge(n):
    return f"assets/img/badges/badge-{n:02d}{'-green' if GREEN_BADGES else ''}.png"


# --------------------------------------------------------------------------
# Content: nine fundamentals (PDF slides 9-30 + the reference HTML)
# --------------------------------------------------------------------------
F = [
    dict(
        t="Right to Life, Nourishment and Procreation",
        short="Right to life",
        d="Architecture must recognize that all living beings possess an inherent right to exist, feed, reproduce, and sustain their populations. Built interventions should not threaten these fundamental life processes.",
        p=["Protect natural resources", "Host wildlife, ecosystems and plant life"],
        cover="f01-birds-palace.jpg",
        lead=[("f01-birds-palace.jpg", "“The Birds’ Palace” by Studio Ossidiana, Vondelpark, Amsterdam")],
        blocks=[
            dict(h="Room to nest",
                 x="Nooks, ledges and cavities in buildings give birds safe places to nest and raise their young.",
                 rows=[[("f01-nest.jpg", "A nest settled into a building ledge"),
                        ("f01-bird-nest.jpg", "Feeding the young"),
                        ("f01-swift-brick.jpg", "A nesting cavity built into a brick wall")]]),
            dict(h="The Birds’ Palace",
                 x="“The Birds’ Palace” is a floating, modern sculpture/installation by Studio Ossidiana designed as an “island” for both birds and people. It was previously featured in the Vondelpark in Amsterdam and featured in the KadS 2021 Art in the Schinkel exhibition there.",
                 rows=[[("f01-birds-palace-drawing.jpg", "Drawing of the installation"),
                        ("f01-palace-detail-1.jpg", "Perches and feeders"),
                        ("f01-palace-detail-2.jpg", "Stacked bird platforms"),
                        ("f01-palace-detail-3.jpg", "Perforated nesting tower")]]),
            dict(h="Protecting natural resources",
                 x="Materials already in circulation can be put back to work instead of drawing on new resources.",
                 rows=[[("f01-bottles.jpg", "Glass bottles collected for reuse"),
                        ("f01-bottle-wall.jpg", "A wall built from reclaimed bottles")],
                       [("f01-plastering.jpg", "Finishing a wall by hand"),
                        ("f01-painting-wall.jpg", "Applying the final wall finish")]]),
        ],
        sources=["“The Birds’ Palace”, Studio Ossidiana — KadS 2021 Art in the Schinkel, Amsterdam."],
    ),
    dict(
        t="Freedom to Continue Natural Movement",
        short="Natural movement",
        d="The movement of wildlife and natural flows is essential for feeding, breeding, migration, and genetic diversity. Architecture must avoid becoming a barrier to these fundamental life processes.",
        p=["Avoid blocking existing pathways", "Replace blocked pathways", "Consider flight paths and waterways"],
        cover="f02-hedgehog-highway.jpg",
        lead=[("f02-hedgehog-highway.jpg", "A “hedgehog highway”: a small opening in a garden fence keeps a route open")],
        blocks=[
            dict(h="When walls divide",
                 x="Long, solid boundary walls cut straight across the routes animals use every day.",
                 rows=[[("f02-boundary-wall-1.jpg", "A continuous solid boundary wall"),
                        ("f02-boundary-wall-2.jpg", "No way through for small animals")]]),
            dict(h="A wall with openings",
                 x="A 10′ × 8′ boundary wall that lets life through: blocks with smaller holes (Ø10/20/30 mm), clay cups (Ø75/100/125 mm) and openings on the wall (Ø150/200/250 mm) at selected locations.",
                 aside=("f02-wall-block.jpg", "Block with small holes, set into a brick wall"),
                 rows=[[("f02-wall-openings-drawing.png", "Elevation: blocks with smaller holes, clay cups and openings on the wall")]]),
        ],
        practice="Boundary walls with openings (150–250 mm), clay cups and small-hole blocks let small animals and insects pass and nest.",
    ),
    dict(
        t="Interconnectivity of Broader Ecosystems",
        short="Interconnectivity",
        d="Ecosystems function as interconnected networks rather than isolated units. Architecture must strengthen these relationships and ensure that existing ecosystems are not further subjected to habitat fragmentation.",
        p=["Connect existing fragmented ecosystems", "Introduce new ecosystems for improved connection", "Prevent the fragmentation of existing ecosystems and habitats"],
        cover="f03-eco-link.jpg",
        lead=[("f03-eco-link.jpg", "The Eco-Bridge in Singapore has significantly contributed to reduced roadkills (Mongabay)")],
        blocks=[],
        practice="Singapore’s Eco-Link bridge over a highway has helped reduce roadkill.",
        sources=["Eco-Bridge, Singapore — image and note via Mongabay."],
    ),
    dict(
        t="Understanding Diverse Ecosystems",
        short="Understanding ecosystems",
        d="Ethical architecture requires knowledge, humility, and continuous learning about natural systems.",
        p=["Take part in inter-disciplinary understanding of ecosystems", "Create awareness", "Promote eco-centric values"],
        cover="f04-field-visit.jpg",
        lead=[("f04-wetland-walk.jpg", "A boardwalk through a wetland"),
              ("f04-field-visit.jpg", "Learning together in the field")],
        blocks=[],
    ),
    dict(
        t="Embrace and Retain Native and Local Biodiversity",
        short="Native biodiversity",
        d="Native biodiversity forms the backbone of resilient ecosystems and cultural identity.",
        p=["Protect native and endemic species", "Introduce natives and endemics", "Replace introduced or invasive species with native species"],
        cover="f05-water-garden.jpg",
        lead=[("f05-water-garden.jpg", "Water gardens in Sigiriya, Sri Lanka, by Channa Daswatte")],
        blocks=[
            dict(h="Keeping mature trees",
                 x="Existing trees are retained and protected, with the ground around their trunks left open.",
                 rows=[[("f05-tree-well-1.jpg", "Building a stone tree well around a mature trunk"),
                        ("f05-tree-well-2.jpg", "The finished tree well")]]),
            dict(h="Letting the ground breathe",
                 x="Permeable grass pavers keep soil, roots and water connected beneath paths and paving.",
                 rows=[[("f05-paver-path.jpg", "A grass-paver path"),
                        ("f05-paver-1.jpg", "Permeable pavers around a tree"),
                        ("f05-paver-2.jpg", "Open-cell pavers")]]),
            dict(h="Restoring water",
                 x="A pond, edged in stone, is given back to plant life.",
                 rows=[[("f05-pond-before.jpg", "The pond edge during works"),
                        ("f05-pond-after.jpg", "Vegetation returning around the pond")]]),
        ],
        practice="Retaining mature trees with stone tree-wells, and permeable grass pavers around trunks.",
        sources=['<a href="https://www.architecturaldigest.in/story/inside-the-splendid-water-gardens-of-sigiriya-in-sri-lanka-channa-daswatte/" rel="noopener" target="_blank">Inside the splendid water gardens of Sigiriya — Architectural Digest India</a>'],
    ),
    dict(
        t="Net Positive Outcome",
        short="Net positive",
        d="Architecture must aspire to leave the environment better than it was before intervention.",
        p=["Weigh positive and negative impacts", "Provide overall positive outcomes"],
        cover="f06-bee-brick.jpg",
        lead=[("f06-bee-brick.jpg", "A bee brick set into a garden wall among flowering plants")],
        blocks=[],
    ),
    dict(
        t="Minimal Impact",
        short="Minimal impact",
        d="Restraint and humility are essential to ethical architectural practice.",
        p=["Touch the earth lightly", "Be mindful of cascading impacts", "Build small", "Retrofit green infrastructure"],
        cover="f07-stilt-house-1.jpg",
        lead=[("f07-stilt-house-1.jpg", "Lifted on posts above the slope"),
              ("f07-stilt-house-2.jpg", "Touching the ground only where it must")],
        blocks=[
            dict(h="Retrofitting green infrastructure",
                 x="Working with water and stone so that wildlife returns.",
                 rows=[[("f07-gabion-stream.jpg", "A stone-gabion stream edge"),
                        ("f07-deer-pond.jpg", "Wildlife at the water’s edge")]]),
        ],
        cascade=[
            ("Initial action (construction)", "<mark>Land clearing for a new building</mark> removes trees and vegetation."),
            ("Primary impact", "Soil exposure leads to immediate <mark>erosion</mark>."),
            ("Secondary impact (cascading)", "Runoff carries this exposed soil (sediment) into nearby streams, causing <mark>water pollution</mark> and increasing water turbidity."),
            ("Tertiary impact (cascading)", "<mark>Reduced sunlight penetration</mark> due to murky water kills aquatic plants, <mark>reducing oxygen levels</mark>, which leads to the death of fish species, <mark>destroying the local aquatic ecosystem</mark>."),
            ("Long-term impact (cascading)", "The loss of vegetation <mark>destabilizes the surrounding hillside</mark>, causing a <mark>landslide</mark> years later during heavy rain, altering the landscape permanently."),
        ],
        practice="Lifting buildings on posts avoids much of this cascade.",
    ),
    dict(
        t="Mindful and Responsible Construction",
        short="Responsible construction",
        d="Ethics extend beyond design intent into construction practice.",
        p=["Limit construction footprint", "Plan construction space at design stage", "Execute and manage construction with care"],
        cover="f08-tree-fence-1.jpg",
        lead=[("f08-tree-fence-1.jpg", "Tree protection fencing around mature trees"),
              ("f08-tree-fence-2.jpg", "“Keep out — tree protection area”")],
        blocks=[
            dict(h="Building in forested ground",
                 x="Every site decision — access, excavation, storage, temporary shelter — leaves a mark on the land around it.",
                 rows=[[("f08-site-clearing.jpg", "Site clearing on a forested slope"),
                        ("f08-site-excavation.jpg", "Excavation")],
                       [("f08-site-frame.jpg", "A structure rising among trees"),
                        ("f08-site-hut.jpg", "A temporary site building")]]),
            dict(h="Plan construction space at design stage",
                 x="Cranes, access, storage, site offices and protected zones are drawn up before work begins.",
                 rows=[[("f08-site-model.jpg", "Construction site layout, modelled"),
                        ("f08-site-plan.jpg", "Example site plan")]]),
        ],
        practice="Fence off tree protection areas and plan the site layout before work begins.",
    ),
    dict(
        t="Commitment to Continuous Accountability",
        short="Accountability",
        d="Ethical responsibility does not end at project completion.",
        p=["Collect site data and evaluate it", "Follow maintenance instructions", "Plan for refuse and demolition"],
        cover="f09-verandah.jpg",
        lead=[("f09-verandah.jpg", "A building lived in, and looked after")],
        blocks=[],
        practice="Toolkits include a data collection sheet, evaluation sheet, construction site instructions, example site plan and maintenance instructions.",
    ),
]
for i, f in enumerate(F, 1):
    f["n"] = i
    f["url"] = f"fundamental-{i:02d}.html"


# --------------------------------------------------------------------------
# Shared fragments
# --------------------------------------------------------------------------
def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#154734">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Eco-Sensitive Built Environment — Sri Lanka">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<link rel="icon" type="image/png" href="{badge(5)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v={asset_v("style.css")}">
</head>
<body id="top">
<a class="skip" href="#content">Skip to content</a>
"""


def masthead(current):
    def a(href, label, key, cls=""):
        cur = ' aria-current="page"' if key == current else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{href}"{c}{cur}>{label}</a>'
    return f"""<header class="masthead"><div class="wrap"><nav aria-label="Main">
{a("framework.html", "Framework", "framework", "side")}
{a("index.html", "Eco-Sensitive", "home", "brand")}
{a("toolkit.html", "Toolkit", "toolkit", "side")}
</nav></div></header>
"""


FOOT = f"""<footer><div class="wrap">
<ul><li><a href="framework.html">Framework</a></li><li><a href="index.html#fundamentals">Fundamentals</a></li><li><a href="toolkit.html">Toolkit</a></li></ul>
<ul><li>WNPS</li><li>SLIA</li><li>Neem Team</li></ul>
<ul><li><a href="#top">Back to top</a></li></ul>
<p class="fine">A framework for an eco-sensitive built environment in Sri Lanka — a collaboration between the Wildlife and Nature Protection Society, the Sri Lanka Institute of Architects and Neem Team. {YEAR}.</p>
</div></footer>
<script src="assets/site.js?v={asset_v("site.js")}"></script>
</body>
</html>
"""


# Drawings/graphics on white: multiply-blend so they sit directly on the paper colour.
ON_WHITE = {"sustainability-wordcloud.jpg", "ecosystem-globe.jpg", "f01-birds-palace-drawing.jpg",
            "f02-wall-openings-drawing.png", "f08-site-model.jpg", "f08-site-plan.jpg"}


VARIANT_WIDTHS = (480, 800, 1200)


def variants(f):
    """Smaller copies for phones/tablets (assets/img/w/). The original stays the largest candidate."""
    w, h = size(f)
    out = []
    src = IMG / f
    for vw in VARIANT_WIDTHS:
        if w <= vw * 1.15:
            continue
        name = f"w/{Path(f).stem}-{vw}.jpg"
        dst = IMG / name
        if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
            dst.parent.mkdir(exist_ok=True)
            with Image.open(src) as im:
                im = im.convert("RGB")
                im.resize((vw, round(h * vw / w)), Image.LANCZOS).save(dst, "JPEG", quality=84, optimize=True, progressive=True)
        out.append((name, vw))
    out.append((f, w))
    return out


def srcset(f):
    return ", ".join(f"assets/img/{n} {vw}w" for n, vw in variants(f))


def fig(f, cap, sizes="100vw", lazy=True):
    w, h = size(f)
    blend = ' class="on-white"' if f in ON_WHITE else ""
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    cap_html = f"<figcaption>{e(cap)}</figcaption>" if cap else ""
    return (f'<figure><img{blend} src="assets/img/{f}" srcset="{srcset(f)}" sizes="{sizes}"'
            f' data-full="assets/img/{f}" width="{w}" height="{h}" alt="{e(cap)}"'
            f' decoding="async"{load}>{cap_html}</figure>')


def mobile_chunks(ars, width=290, gap=10, min_w=100, min_h=100):
    """Group a row's images for phones: side by side while each stays readable, else a new line."""
    chunks, cur = [], []
    for i in range(len(ars)):
        trial = cur + [i]
        tot = sum(ars[j] for j in trial)
        avail = width - gap * (len(trial) - 1)
        ok = len(trial) <= 3 and avail / tot >= min_h and all(avail * ars[j] / tot >= min_w for j in trial)
        if ok or not cur:
            cur = trial
        else:
            chunks.append(cur)
            cur = [i]
    chunks.append(cur)
    return chunks


def row(items, lazy=True, gap=16):
    """Justified row: equal heights, widths ∝ aspect ratio, never upscaled past source pixels.
    On phones the same images regroup into smaller justified rows (see .sub in the CSS)."""
    dims = [size(f) for f, _ in items]
    ars = [w / h for w, h in dims]
    total = sum(ars)
    maxw = min(h for _, h in dims) * total + gap * (len(items) - 1)
    desk_w = min(maxw, 1376)
    html = []
    for chunk in mobile_chunks(ars):
        ctot = sum(ars[j] for j in chunk)
        html.append('<div class="sub">')
        for j in chunk:
            f, cap = items[j]
            sizes = f"(max-width:720px) {max(30, round(100 * ars[j] / ctot))}vw, {round(desk_w * ars[j] / total)}px"
            html.append(fig(f, cap, sizes=sizes, lazy=lazy).replace("<figure>", f'<figure style="flex:{ars[j]:.4f} 1 0%">', 1))
        html.append("</div>")
    gaps = gap * (len(items) - 1)
    cap = f"min({int(maxw)}px, calc(78vh * {total:.4f} + {gaps}px))"
    return f'<div class="row" style="max-width:{cap}">' + "".join(html) + "</div>"


FOCUS = {"framework-process.jpg": "50% 0%", "skin-of-building.jpg": "50% 20%", "f07-stilt-house-1.jpg": "50% 40%"}


def card(f, kicker, title, href, cat, lazy=True):
    w, h = size(f)
    pos = f' style="object-position:{FOCUS[f]}"' if f in FOCUS else ""
    load = ' loading="lazy"' if lazy else ""
    return (f'<li data-cat="{cat}"><a class="card" href="{href}" aria-label="{e(kicker)}: {e(title)}">'
            f'<div class="frame"><img src="assets/img/{f}" srcset="{srcset(f)}" width="{w}" height="{h}" alt="" decoding="async"{load}{pos}'
            f' sizes="(max-width:720px) 100vw, (max-width:1000px) 50vw, 460px"></div>'
            f'<div class="banner"><small>{e(kicker)}</small>{e(title)}</div></a></li>')


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
def page_home():
    fc = {f["n"]: card(f["cover"], f"Fundamental {f['n']:02d}", f["t"], f["url"], "fundamentals", lazy=f["n"] > 3) for f in F}
    oc = {
        "panel": card("display-panel.jpg", "Framework", "The display panel", "framework.html#forum", "framework"),
        "process": card("framework-process.jpg", "Toolkit", "The framework process", "toolkit.html#process", "toolkit"),
        "guide": card("guidebook-presentation.jpg", "Framework", "Presenting the guidebook", "framework.html#guidebook", "framework"),
        "skin": card("skin-of-building.jpg", "Toolkit", "Design approach — skin of the building", "toolkit.html#design", "toolkit"),
        "forum": card("forum-4.jpg", "Framework", "Public forum", "framework.html#forum", "framework"),
        "team": card("team-workshop.jpg", "Framework", "Developing the framework", "framework.html#process", "framework"),
        "globe": card("ecosystem-globe.jpg", "Framework", "Why it matters", "framework.html#why", "framework"),
        "cup": card("sustainability-wordcloud.jpg", "Framework", "Empty the cup", "framework.html#cup", "framework"),
        "way": card("way-forward.jpg", "Toolkit", "Way forward", "toolkit.html#way-forward", "toolkit"),
    }
    order = [fc[1], oc["panel"], fc[2], fc[3], oc["process"], fc[4], oc["guide"], fc[5], fc[6],
             oc["skin"], fc[7], oc["forum"], fc[8], fc[9], oc["team"], oc["globe"], oc["cup"], oc["way"]]
    body = f"""{masthead("home")}
<main id="content">
<section class="statement"><div class="wrap">
<h1>A framework for an <b><span class="nowrap">eco-sensitive</span> built environment</b> in Sri Lanka</h1>
<p>Nine fundamentals and their principles for architects and allied professionals, by the Wildlife and Nature Protection Society, the Sri Lanka Institute of Architects and Neem Team.</p>
<div class="partners">
<img src="assets/img/logo-wnps.png" width="156" height="187" alt="Wildlife and Nature Protection Society">
<img class="wide" src="assets/img/logo-slia.png" width="324" height="127" alt="Sri Lanka Institute of Architects">
<img src="assets/img/logo-neem-team.png" width="121" height="132" alt="Neem Team">
</div>
</div></section>
<section class="wrap" id="fundamentals" aria-label="Index">
<div class="tabs" role="group" aria-label="Filter">
<button type="button" data-filter="all" aria-pressed="true">Selection</button>
<button type="button" data-filter="fundamentals" aria-pressed="false">Fundamentals</button>
<button type="button" data-filter="framework" aria-pressed="false">Framework</button>
<button type="button" data-filter="toolkit" aria-pressed="false">Toolkit</button>
</div>
<ul class="grid">
{chr(10).join(order)}
</ul>
</section>
</main>
"""
    return head("Eco-Sensitive Built Environment — Sri Lanka",
                "A framework of nine fundamentals for an eco-sensitive built environment in Sri Lanka.") + body + FOOT


def page_fundamental(f):
    n = f["n"]
    prev_f, next_f = F[(n - 2) % 9], F[n % 9]
    parts = [masthead("")]
    parts.append(f"""<main id="content">
<section class="feature"><div class="wrap">
<div class="meta"><span>Fundamental {n:02d} / 09</span><span>Sri Lanka, {YEAR}</span></div>
<div class="feature-grid">
<div><h1 class="title">{e(f["t"])}</h1>
<p class="lede">{e(f["d"])}</p></div>
<img class="badge" src="{badge(n)}" width="586" height="586" alt="Fundamental {n:02d} badge">
</div>
</div></section>
<div class="wrap">
{row(f["lead"], lazy=False)}
<section class="cols">
<h2 class="label"><span class="n">{len(f["p"]):02d}</span>Principles</h2>
<ol class="principles">{"".join(f"<li>{e(p)}</li>" for p in f["p"])}</ol>
</section>
""")
    for b in f.get("blocks", []):
        parts.append('<section class="block">')
        if b.get("aside"):
            af, acap = b["aside"]
            parts.append(f'<div class="split" style="border-top:0;padding-top:0"><div class="prose"><h3>{e(b["h"])}</h3><p>{e(b["x"])}</p></div>{fig(af, acap, sizes="(max-width:720px) 100vw, 50vw")}</div>')
        else:
            parts.append(f'<div class="block-head"><h2>{e(b["h"])}</h2><p>{e(b["x"])}</p></div>')
        for r in b["rows"]:
            parts.append(row(r))
        parts.append("</section>")
    if f.get("cascade"):
        parts.append('<section class="cols"><div><h2 class="label">Be mindful of cascading impacts</h2>'
                     '<p style="margin:.6em 0 0;max-width:24ch">Example: building construction in a forested area.</p></div><ol class="cascade">')
        for k, v in f["cascade"]:
            parts.append(f"<li><b>{e(k)}</b><span>{v}</span></li>")
        parts.append("</ol></section>")
    if f.get("practice"):
        parts.append(f'<aside class="note"><h2 class="label">In practice</h2><p>{e(f["practice"])}</p></aside>')
    if f.get("sources"):
        parts.append('<details class="more"><summary>Sources &amp; credits</summary><div class="sources">'
                     + "".join(f"<p>{s}</p>" for s in f["sources"]) + "</div></details>")
    others = [F[(n - 1 + k) % 9] for k in (1, 2, 3)]
    parts.append(f"""<section class="others"><h2 class="label">Other fundamentals</h2>
<ul class="grid" style="padding-bottom:0">{"".join(card(o["cover"], f"Fundamental {o['n']:02d}", o["t"], o["url"], "fundamentals") for o in others)}</ul>
<nav class="pager" aria-label="Fundamentals"><a href="{prev_f["url"]}">&larr; {prev_f["n"]:02d} {e(prev_f["short"])}</a><a href="{next_f["url"]}">{next_f["n"]:02d} {e(next_f["short"])} &rarr;</a></nav>
</section>
</div>
</main>
""")
    return head(f"{n:02d} {f['t']} — Eco-Sensitive Built Environment", f["d"]) + "".join(parts) + FOOT


def page_framework():
    left = ["Ecosystem", "Food chain", "Biosphere", "Endemic species", "Fauna & flora", "Co-existence", "Endangered species"]
    right = ["Wildlife corridors", "Natural balance", "Biodiversity", "Native species", "Rewilding", "Interconnectivity", "Habitat restoration"]
    gw, gh = size("ecosystem-globe.jpg")
    badges = "".join(
        f'<li><a href="{f["url"]}"><img src="{badge(f["n"])}" width="586" height="586" alt="" loading="lazy">'
        f'<div><small>Fundamental {f["n"]:02d}</small><span>{e(f["t"])}</span></div></a></li>' for f in F)
    body = f"""{masthead("framework")}
<main id="content">
<section class="feature"><div class="wrap">
<div class="meta"><span>The framework</span><span>WNPS · SLIA · Neem Team</span></div>
<h1 class="title">An <span class="nowrap">eco-sensitive</span> built environment</h1>
<p class="lede">A framework for architects and allied professionals in Sri Lanka, developed by the Wildlife and Nature Protection Society, the Sri Lanka Institute of Architects and Neem Team.</p>
</div></section>

<div class="wrap">
<section class="split" id="cup">
<div><p class="quote" style="text-align:left;padding:0">Empty <b>the cup</b></p>
<p class="prose" style="margin-top:22px">Sustainability has become a crowded word. Before we build, we set aside what we think we already know — and start again from the living systems around us.</p></div>
{fig("sustainability-wordcloud.jpg", "The vocabulary of sustainability", sizes="(max-width:720px) 100vw, 50vw")}
</section>

<section id="why" style="border-top:1px solid var(--line);padding:clamp(36px,5vw,72px) 0">
<p class="quote" style="padding-top:0"><b>Desperate, helpless moments</b> where communities lose everything…</p>
<div class="globe">
<ul>{"".join(f"<li>{e(x)}</li>" for x in left)}</ul>
<figure><img class="on-white" src="assets/img/ecosystem-globe.jpg" srcset="{srcset("ecosystem-globe.jpg")}" sizes="(max-width:720px) 100vw, 40vw" data-full="assets/img/ecosystem-globe.jpg" width="{gw}" height="{gh}" alt="An illustrated world of forest, river, mountains and sea" loading="lazy"></figure>
<ul>{"".join(f"<li>{e(x)}</li>" for x in right)}</ul>
</div>
</section>

<section class="block" id="process">
<div class="block-head"><h2>Developing the framework</h2><p>The fundamentals and their principles were worked out together, session by session, by the three partner organisations.</p></div>
{row([("team-workshop.jpg", "A working session of the framework team")])}
</section>

<section class="block" id="guidebook">
<div class="block-head"><h2>Presenting the guidebook</h2><p>The guidebook was presented to the Minister of Housing, Construction and Water Supply, Dr. Susil Ranasinghe.</p></div>
{row([("guidebook-presentation.jpg", "Presenting the guidebook — Minister of Housing, Construction and Water Supply, Dr. Susil Ranasinghe")])}
</section>

<section class="block" id="forum">
<div class="block-head"><h2>Display panel &amp; public forum</h2><p>The nine fundamentals were shared on a display panel and discussed in an open public forum.</p></div>
{row([("display-panel.jpg", "Display panel")])}
{row([("forum-1.jpg", "Public forum"), ("forum-2.jpg", "Public forum")])}
{row([("forum-3.jpg", "Public forum"), ("forum-4.jpg", "Public forum — Fundamental 01")])}
</section>

<section class="cols" style="margin-top:clamp(30px,4vw,60px)">
<div><h2 class="label"><span class="n">09</span>Fundamentals</h2>
<p style="margin:.6em 0 0;max-width:26ch">Select a fundamental to read its principles and see it in practice.</p></div>
<ul class="badges">{badges}</ul>
</section>
</div>
</main>
"""
    return head("The Framework — Eco-Sensitive Built Environment",
                "How the framework for an eco-sensitive built environment in Sri Lanka came together.") + body + FOOT


def page_toolkit():
    check = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M7.5 12.5l3 3 6-6.5"/></svg>'
    wf, wh = size("way-forward.jpg")
    body = f"""{masthead("toolkit")}
<main id="content">
<section class="feature"><div class="wrap">
<div class="meta"><span>Toolkit &amp; implementation</span><span>2026 — 2027</span></div>
<h1 class="title">From fundamentals to practice</h1>
<p class="lede">Nine distinct toolkits will turn the fundamentals and principles into tools that architects and allied professionals can use on every project.</p>
</div></section>

<div class="wrap">
<section class="stack" id="implementation">
<h2 class="label">Implementation</h2>
<ol class="tasks">
<li class="done"><p>Developing and launching the “Fundamentals and Principles”</p><span class="when">{check}Completed<br>Feb 2026</span></li>
<li><p>Development of practical tools to establish nine distinct toolkits, enabling use by architects and allied professionals.</p><span class="when">Publication of version 1<br>by Feb 2027</span></li>
<li><p>Awareness and engagement events</p><span class="when">Milestone events<br>May 2026 · Aug 2026<br>Nov 2026 · Feb 2027</span></li>
<li><p>Sustained collaboration with stakeholders to embed eco-centric values in construction practices.</p><span class="when">Long-term engagement</span></li>
</ol>
</section>

<section class="split" id="process">
{fig("framework-process.jpg", "A framework for an eco-sensitive built environment — the process", sizes="(max-width:720px) 100vw, 50vw")}
<div>
<h2 class="label" style="margin-bottom:14px">The framework process</h2>
<ol class="steps">
<li><div><b>Feasibility study</b><ul><li>Data gathering system</li></ul></div></li>
<li><div><b>Design</b><ul><li>Evaluation &amp; establish parameters</li><li>Schematic design</li><li>Detail design</li></ul></div></li>
<li><div><b>Construction</b><ul><li>Instruction sheet for responsible personnel for site</li><li>Site plan — example</li></ul></div></li>
<li><div><b>Operation &amp; maintenance</b></div></li>
<li><div><b>Refuse &amp; demolition</b></div></li>
</ol>
</div>
</section>

<section class="cols" id="documents">
<h2 class="label">Standard documents</h2>
<ol class="list-big">
<li><span>Data collection sheet<small>For use during site visits</small></span></li>
<li>Data evaluation sheet</li>
<li>Instructions for construction site planning</li>
<li>Example site plan</li>
<li>Maintenance instructions</li>
</ol>
</section>

<section class="split" id="design">
<div>
<h2 class="label" style="margin-bottom:14px">Design approach</h2>
<ol class="list-big">
<li>Building envelope</li>
<li>Massing — solid / void ratio</li>
<li>Orientation</li>
<li><span>Structural system<small>Substructure, superstructure</small></span></li>
</ol>
</div>
{fig("skin-of-building.jpg", "Skin of the building — vertical, secondary and horizontal skins over substructure and superstructure", sizes="(max-width:720px) 100vw, 50vw")}
</section>
</div>

<section class="bleed" id="way-forward">
<img src="assets/img/way-forward.jpg" srcset="{srcset("way-forward.jpg")}" sizes="100vw" width="{wf}" height="{wh}" alt="Aerial view of a coastline where palms, road and sea meet" loading="lazy">
<h2>Way forward…?</h2>
</section>
</main>
"""
    return head("Toolkit & Implementation — Eco-Sensitive Built Environment",
                "Implementation plan, framework process, standard documents and design approach.") + body + FOOT


def root_relative(html):
    """The 404 page is served at any missing path (e.g. /a/b), so its links must start at the site root."""
    html = re.sub(r'((?:src|href|data-full)=")(?!https?:|#|/|mailto:)', r"\1/", html)
    html = re.sub(r'(srcset="[^"]*")', lambda m: re.sub(r'(^srcset="|, )(?=assets/)', r"\1/", m.group(1)), html)
    return html.replace('href="/index.html"', 'href="/"')


def page_404():
    picks = [F[0], F[4], F[8]]
    body = f"""{masthead("")}
<main id="content">
<section class="statement"><div class="wrap">
<h1>Page <b>not found</b></h1>
<p>This page has moved or never existed. Start again from the index, or visit one of the fundamentals.</p>
</div></section>
<section class="wrap others" style="padding-top:0"><h2 class="label">Fundamentals</h2>
<ul class="grid" style="padding-bottom:0">{"".join(card(o["cover"], f"Fundamental {o['n']:02d}", o["t"], o["url"], "fundamentals") for o in picks)}</ul>
<nav class="pager" aria-label="Back"><a href="index.html">&larr; Back to the index</a></nav>
</section>
</main>
"""
    return root_relative(head("Page not found — Eco-Sensitive Built Environment",
                              "This page could not be found.") + body + FOOT)


def main():
    out = {"index.html": page_home(), "framework.html": page_framework(), "toolkit.html": page_toolkit(),
           "404.html": page_404()}
    for f in F:
        out[f["url"]] = page_fundamental(f)
    for name, html in out.items():
        (ROOT / name).write_text(html, encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    main()
