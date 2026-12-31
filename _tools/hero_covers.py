"""Generate a unique hero cover for every post in _posts/.

Each cover is drawn from the post's title and categories: a topic motif
(network, pipeline, layers, data scatter or decision grid) whose layout is
seeded by the post slug, so no two covers are the same. Output PNGs carry no
metadata chunks.

Usage (from the repo root):
    python3 _tools/hero_covers.py            # all posts, skips existing covers
    python3 _tools/hero_covers.py --force    # regenerate everything
    python3 _tools/hero_covers.py --default  # also rebuild assets/images/og-default.png

Requires Pillow. Fonts (Playfair Display, IBM Plex Mono; SIL OFL) are
downloaded to ~/.cache/hero-covers on first run.
"""
import hashlib, math, os, random, re, sys, textwrap, urllib.request
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 800
BG = (47, 47, 65)
INK = (255, 255, 255)
MUTED = (150, 150, 170)
TEAL = (79, 163, 160)
BLUE = (227, 237, 245)
SAND = (236, 235, 228)
RED = (229, 38, 31)
OUT_DIR = "assets/images/heroes"
FONT_DIR = os.path.expanduser("~/.cache/hero-covers")
FONTS = {
    "Playfair.ttf": "https://github.com/google/fonts/raw/main/ofl/playfairdisplay/PlayfairDisplay%5Bwght%5D.ttf",
    "PlexMono.ttf": "https://github.com/google/fonts/raw/main/ofl/ibmplexmono/IBMPlexMono-Regular.ttf",
    "PlexMonoSemi.ttf": "https://github.com/google/fonts/raw/main/ofl/ibmplexmono/IBMPlexMono-SemiBold.ttf",
}


def font(name, size, weight=None):
    path = os.path.join(FONT_DIR, name)
    if not os.path.exists(path):
        os.makedirs(FONT_DIR, exist_ok=True)
        urllib.request.urlretrieve(FONTS[name], path)
    f = ImageFont.truetype(path, size)
    if weight:
        f.set_variation_by_axes([weight])
    return f


def front_matter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    fm = m.group(1) if m else ""
    title = re.search(r'^title:\s*"?(.*?)"?\s*$', fm, re.M).group(1)
    cats = re.search(r"^categories:\s*\[(.*?)\]", fm, re.M)
    cats = [c.strip() for c in cats.group(1).split(",")] if cats else []
    return title.replace('\\"', '"'), [c for c in cats if c]


FAMILY_RULES = [
    ("modular", r"modular enterprise"),
    ("layers", r"layer|stack|moat|operating model|seven reports|compound|99\.9|ninety"),
    ("graph", r"graph|ontology|semantic|mesh|meaning|retrieval|blockchain|knowledge"),
    ("flow", r"pipeline|logging|lake|update-heavy|workload|billing|dynamodb|configuration|availability|deploy|video|pdf|scanner|security|chatbot"),
    ("signal", r"lda|topic|nlp|sentiment|entity|summari|regression|dataset|rag|verification|cohort|publisher|ads|llm|machine learning"),
    ("grid", r"."),
]


FAMILY_BY_SLUG = {
    "the-modular-enterprise-shift": "modular",
    "strategy-is-mostly-saying-no": "grid",
    **dict.fromkeys(["context-layer-semantic-layer-ontology", "seven-reports-one-bottleneck",
                     "the-moat-is-the-workflow-not-the-model",
                     "ninety-nine-point-nine-percent-accurate-thirty-seven-percent-successful"], "layers"),
    **dict.fromkeys(["agents-are-a-retrieval-problem", "data-mesh-finally-has-a-forcing-function",
                     "the-next-vendor-lock-in-is-meaning", "graph-database-introduction", "ontology-primer"], "graph"),
    **dict.fromkeys(["cloudflare-logging-pipeline", "how-notion-rebuilt-its-data-lake",
                     "the-update-heavy-workload-nobody-designs-for", "zomato-billing-tidb-to-dynamodb",
                     "doordash-logistics-configuration-platform", "instacart-real-time-availability",
                     "deployment-framework-static-model", "turning-short-videos-into-knowledge-cards",
                     "recovering-highlights-from-a-pdf", "running-an-ai-security-scanner-without-wasting-money",
                     "systematised-steps-chatbot-development", "overview-of-blockchain-technology",
                     "what-is-proof-of-concept"], "flow"),
    **dict.fromkeys(["topic-modelling-latent-dirichlet-allocation", "standard-metrics-for-lda-model-comparison",
                     "interpreting-topic-model-visualization-ldavis-package",
                     "data-science-methods-for-small-dataset-regression",
                     "sentiment-analysis-methods-and-pre-trained-models-review",
                     "name-entity-recognition-pre-trained-models-review",
                     "automated-text-summarization-introduction-and-types", "rag-fusion-reciprocal-rank-fusion",
                     "chain-of-verification", "cohort-analysis", "selecting-publisher-for-display-ads",
                     "low-stock-is-a-product-decision"], "signal"),
}


def family(title, cats, slug=""):
    if slug in FAMILY_BY_SLUG:
        return FAMILY_BY_SLUG[slug]
    hay = (title + " " + " ".join(cats)).lower()
    for fam, pat in FAMILY_RULES:
        if re.search(pat, hay):
            return fam
    return "grid"


def rgba(c, a):
    return (*c, a)


# Each motif draws inside box (x0, y0, x1, y1) on an RGBA overlay.
def m_graph(d, r, box):
    x0, y0, x1, y1 = box
    target, pts, tries = r.randint(15, 22), [], 0
    while len(pts) < target and tries < 5000:
        tries += 1
        p = (r.uniform(x0 + 20, x1 - 20), r.uniform(y0 + 20, y1 - 20))
        if all(math.dist(p, q) > 70 for q in pts):
            pts.append(p)
    edges, seen = set(), {0}
    while len(seen) < len(pts):
        i, j = min(((a, b) for a in seen for b in range(len(pts)) if b not in seen),
                   key=lambda e: math.dist(pts[e[0]], pts[e[1]]))
        edges.add(tuple(sorted((i, j))))
        seen.add(j)
    for i, p in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda j: math.dist(p, pts[j]))[1:r.choice([2, 3])]
        edges.update(tuple(sorted((i, j))) for j in near)
    for i, j in edges:
        d.line([pts[i], pts[j]], fill=rgba(BLUE, 90), width=2)
    hub = r.randrange(len(pts))
    for i, (x, y) in enumerate(pts):
        rad = 16 if i == hub else r.choice([6, 8, 10, 12])
        col = RED if i == hub else r.choice([TEAL, BLUE, SAND, TEAL])
        d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=rgba(col, 255 if i == hub else 220))
    hx, hy = pts[hub]
    d.ellipse([hx - 30, hy - 30, hx + 30, hy + 30], outline=rgba(RED, 140), width=2)


def m_flow(d, r, box):
    x0, y0, x1, y1 = box
    lanes = r.randint(3, 4)
    lane_h = (y1 - y0) / lanes
    hot_lane = r.randrange(lanes)
    prev_blocks = None
    for li in range(lanes):
        cy = y0 + lane_h * (li + 0.5)
        x = x0 + r.uniform(0, 40)
        blocks = []
        while True:
            w = r.uniform(70, 150)
            if x + w > x1:
                break
            blocks.append((x, cy - 22, x + w, cy + 22))
            x += w + r.uniform(36, 60)
        hi = r.randrange(len(blocks)) if li == hot_lane and blocks else -1
        for k, b in enumerate(blocks):
            fill = rgba(BLUE, 235) if k % 3 else rgba(SAND, 200)
            d.rounded_rectangle(b, 8, fill=fill, outline=rgba(RED, 255) if k == hi else None, width=4)
            if k:
                a = blocks[k - 1][2] + 4
                d.line([(a, cy), (b[0] - 6, cy)], fill=rgba(TEAL, 255), width=3)
                d.polygon([(b[0] - 4, cy), (b[0] - 14, cy - 6), (b[0] - 14, cy + 6)], fill=rgba(TEAL, 255))
        if prev_blocks and blocks:
            s = r.choice(prev_blocks)
            t = min(blocks, key=lambda b: abs((b[0] + b[2]) / 2 - (s[0] + s[2]) / 2))
            sx, tx = (s[0] + s[2]) / 2, (t[0] + t[2]) / 2
            mid = (s[3] + t[1]) / 2
            d.line([(sx, s[3]), (sx, mid), (tx, mid), (tx, t[1] - 4)], fill=rgba(MUTED, 160), width=2)
        prev_blocks = blocks


def slab(d, cx, cy, w, depth, fill, outline=None):
    pts = [(cx - w / 2, cy), (cx, cy - depth), (cx + w / 2, cy), (cx, cy + depth)]
    d.polygon(pts, fill=fill, outline=outline, width=3)


def m_layers(d, r, box):
    x0, y0, x1, y1 = box
    n = r.randint(4, 6)
    cx = (x0 + x1) / 2 + r.uniform(-20, 20)
    w = (x1 - x0) * r.uniform(0.78, 0.92)
    depth = w * 0.24
    gap = (y1 - y0 - 2 * depth) / (n - 1)
    hot = r.randrange(n)
    cols = [TEAL, BLUE, SAND, BLUE, TEAL, SAND]
    r.shuffle(cols)
    for i in range(n):
        cy = y1 - depth - i * gap
        slab(d, cx, cy, w * (1 - i * r.uniform(0.0, 0.05)), depth,
             rgba(cols[i % len(cols)], 120 + 20 * i), rgba(RED, 255) if i == hot else rgba(INK, 60))
        for _ in range(r.randint(2, 6)):
            dx, dy = r.uniform(-0.3, 0.3) * w, r.uniform(-0.25, 0.25) * depth
            d.ellipse([cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4], fill=rgba(BG, 200))


def m_modular(d, r, box):
    # Interface on top, swappable modules in the middle, owned data foundation at the bottom.
    x0, y0, x1, y1 = box
    cx, w = (x0 + x1) / 2, (x1 - x0) * 0.9
    depth = w * 0.22
    slab(d, cx, y1 - depth, w, depth, rgba(SAND, 230), rgba(INK, 80))
    for i in range(3):
        for j in range(3):
            mx = cx + (i - j) * w * 0.15
            my = y1 - depth - 140 + (i + j) * depth * 0.30 - depth * 0.3
            slab(d, mx, my, w * 0.24, depth * 0.24, rgba([TEAL, BLUE, TEAL][(i + j) % 3], 230), rgba(BG, 255))
    slab(d, cx, y0 + depth * 0.6, w * 0.72, depth * 0.7, rgba(BLUE, 70), rgba(RED, 255))


def m_signal(d, r, box):
    x0, y0, x1, y1 = box
    k = r.randint(2, 3)
    centers = [(r.uniform(x0 + 120, x1 - 120), r.uniform(y0 + 110, y1 - 110)) for _ in range(k)]
    cols = [TEAL, BLUE, SAND]
    r.shuffle(cols)
    for ci, (cx, cy) in enumerate(centers):
        sx, sy = r.uniform(40, 80), r.uniform(35, 70)
        for ring in range(1, 4):
            d.ellipse([cx - sx * ring * 0.9, cy - sy * ring * 0.9, cx + sx * ring * 0.9, cy + sy * ring * 0.9],
                      outline=rgba(cols[ci], 70), width=2)
        for _ in range(r.randint(45, 80)):
            x, y = r.gauss(cx, sx), r.gauss(cy, sy)
            if x0 < x < x1 and y0 < y < y1:
                d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=rgba(cols[ci], 210))
    cx, cy = r.choice(centers)
    ang = r.uniform(0, 2 * math.pi)
    ox = min(max(cx + math.cos(ang) * r.uniform(150, 210), x0 + 30), x1 - 30)
    oy = min(max(cy + math.sin(ang) * r.uniform(120, 170), y0 + 30), y1 - 30)
    d.ellipse([ox - 9, oy - 9, ox + 9, oy + 9], fill=rgba(RED, 255))
    d.ellipse([ox - 22, oy - 22, ox + 22, oy + 22], outline=rgba(RED, 150), width=2)


def m_grid(d, r, box):
    x0, y0, x1, y1 = box
    cols, rows = r.choice([(6, 4), (7, 5), (8, 5), (6, 5)])
    cw, ch = (x1 - x0) / cols, (y1 - y0) / rows
    s = min(cw, ch) * 0.62
    filled = set(r.sample(range(cols * rows), r.randint(4, 9)))
    pick = r.choice(sorted(filled))
    for idx in range(cols * rows):
        c, rr = idx % cols, idx // cols
        cx, cy = x0 + cw * (c + 0.5), y0 + ch * (rr + 0.5)
        b = [cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2]
        if idx == pick:
            d.rounded_rectangle(b, 10, fill=rgba(RED, 255))
        elif idx in filled:
            d.rounded_rectangle(b, 10, fill=rgba(r.choice([BLUE, SAND, TEAL]), 220))
        else:
            d.rounded_rectangle(b, 10, outline=rgba(MUTED, 110), width=2)
    pc = (x0 + cw * (pick % cols + 0.5), y0 + ch * (pick // cols + 0.5))
    d.rounded_rectangle([pc[0] - s * 0.75, pc[1] - s * 0.75, pc[0] + s * 0.75, pc[1] + s * 0.75], 14,
                        outline=rgba(RED, 150), width=2)


MOTIFS = {"graph": m_graph, "flow": m_flow, "layers": m_layers, "modular": m_modular,
          "signal": m_signal, "grid": m_grid}


def fit_title(title, max_w, max_lines=4):
    for size in range(68, 34, -2):
        f = font("Playfair.ttf", size, 700)
        avg = f.getlength("abcdefghijklmnopqrstuvwxyz ") / 27
        lines = textwrap.wrap(title, max(8, int(max_w / avg)))
        if len(lines) <= max_lines and all(f.getlength(l) <= max_w for l in lines):
            return f, lines, size
    return f, lines[:max_lines], size


def render(title, label, seed, fam, out):
    r = random.Random(int(hashlib.sha256(seed.encode()).hexdigest(), 16))
    img = Image.new("RGB", (W, H), BG)
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    for x in range(40, W, 40):
        for y in range(40, H, 40):
            d.point((x, y), fill=rgba(INK, 28))
    MOTIFS[fam](d, r, (900, 120, 1520, 680))
    img.paste(over, (0, 0), over)
    d = ImageDraw.Draw(img)
    x = 96
    d.text((x, 150), label.upper(), font=font("PlexMonoSemi.ttf", 22), fill=TEAL)
    f, lines, size = fit_title(title, 720)
    y = 200
    for line in lines:
        d.text((x, y), line, font=f, fill=INK)
        y += int(size * 1.22)
    d.rectangle([x, y + 22, x + 72, y + 27], fill=RED)
    d.text((x, 640), "pahulpreet86.github.io", font=font("PlexMono.ttf", 20), fill=MUTED)
    img.save(out, "PNG", optimize=True)


def set_front_matter_image(path, image):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    fm = m.group(1)
    if re.search(r"^image:", fm, re.M):
        fm = re.sub(r"^image:.*$", f"image: {image}", fm, flags=re.M)
    else:
        fm = re.sub(r"^(description:.*)$", lambda mm: f"{mm.group(1)}\nimage: {image}", fm, count=1, flags=re.M)
    open(path, "w", encoding="utf-8").write(f"---\n{fm}\n---\n" + text[m.end():])


def main():
    force = "--force" in sys.argv
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in sorted(os.listdir("_posts")):
        if not name.endswith(".md"):
            continue
        slug = re.sub(r"^\d+-\d+-\d+-", "", name[:-3])
        out = f"{OUT_DIR}/{slug}.png"
        title, cats = front_matter(f"_posts/{name}")
        fam = family(title, cats, slug)
        label = " · ".join(cats[:2]) if cats else "Essay"
        if len(label) > 40:
            label = cats[0]
        if force or not os.path.exists(out):
            render(title, label, slug, fam, out)
            print(f"{fam:8} {out}")
        set_front_matter_image(f"_posts/{name}", out)
    if "--default" in sys.argv:
        render("Pahulpreet Singh Kohli", "Applied AI · Data platforms · Enterprise architecture",
               "site-default", "graph", "assets/images/og-default.png")
        print("default  assets/images/og-default.png")


if __name__ == "__main__":
    main()
