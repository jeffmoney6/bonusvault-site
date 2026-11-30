# Post-processing for every page: canonical, favicon, og tags, month, "Updated" date and sitemap.
# lastmod per page only changes when the page's content changes (tracked in tools/lastmod.json).
import glob, os, sys, json, hashlib, datetime, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_config import MONTH

ROOT = sys.argv[1]
BASE = "https://bonusvaultcodes.com"
CASINOS = {"stake", "shuffle", "gamdom", "roobet"}
ALTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "og_alt.json")))
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lastmod.json")
state = json.load(open(STATE)) if os.path.exists(STATE) else {}
today = datetime.date.today().isoformat()

def human(d):
    y, m, dd = map(int, d.split("-"))
    return datetime.date(y, m, dd).strftime("%-d %B %Y")

urls = []
for f in sorted(glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True)):
    rel = os.path.relpath(os.path.dirname(f), ROOT)
    if rel.startswith("assets"): continue
    path = "/" if rel == "." else f"/{rel}/"
    t = open(f).read()
    head_add = []
    if 'rel="canonical"' not in t: head_add.append(f'<link rel="canonical" href="{BASE}{path}">')
    if 'rel="icon"' not in t: head_add.append('<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">')
    if 'og:url' not in t: head_add.append(f'<meta property="og:url" content="{BASE}{path}">')
    if 'og:image' not in t:
        name = "home" if path == "/" else (rel if os.path.exists(os.path.join(ROOT, "assets", "og", rel + ".png")) else ("stake" if rel.startswith(("stake-weekly", "stake-promo", "where-to-enter-stake")) else "default"))
        alt = ALTS.get(name, ALTS.get("default", "BonusVault")).replace('"', "&quot;")
        img = f"{BASE}/assets/og/{name}.png"
        head_add.append(f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:type" content="image/png"><meta property="og:image:alt" content="{alt}">')
        head_add.append(f'<meta property="og:site_name" content="BonusVault"><meta property="og:locale" content="en_US">')
        head_add.append(f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}"><meta name="twitter:image:alt" content="{alt}">')
    if 'twitter:title' not in t:
        mt = re.search(r'<meta property="og:title" content="([^"]*)"', t)
        md = re.search(r'<meta property="og:description" content="([^"]*)"', t)
        if mt: head_add.append(f'<meta name="twitter:title" content="{mt.group(1)}">')
        if md: head_add.append(f'<meta name="twitter:description" content="{md.group(1)}">')
    if head_add:
        t = t.replace("</title>", "</title>\n" + "\n".join(head_add), 1)
    t = t.replace("{{MONTH}}", MONTH).replace("{MONTH}", MONTH).replace("{{UPDATED}}", "{UPDATED}")
    t = re.sub(r'<script type="application/ld\+json" id="article-schema">.*?</script>\n?', "", t, flags=re.S)
    t = re.sub(r"<span>Updated [0-9][^<]*</span>", "<span>Updated {UPDATED}</span>", t)
    h = hashlib.sha256(t.encode()).hexdigest()
    rec = state.get(path)
    if not rec or rec["hash"] != h:
        rec = {"hash": h, "date": today}
        state[path] = rec
    t = t.replace("{UPDATED}", human(rec["date"]))
    if path != "/":
        mt = re.search(r'<meta property="og:title" content="([^"]*)"', t)
        mi = re.search(r'<meta property="og:image" content="([^"]*)"', t)
        headline = html.unescape(mt.group(1)) if mt else rel
        art = {"@context":"https://schema.org","@type":"Article","headline":headline[:110],"dateModified":rec["date"],
               "mainEntityOfPage":BASE+path,"inLanguage":"en",
               "author":{"@type":"Organization","name":"BonusVault","url":BASE+"/about/"},
               "publisher":{"@type":"Organization","name":"BonusVault","url":BASE+"/","logo":{"@type":"ImageObject","url":BASE+"/assets/logo.png","width":600,"height":600}}}
        if mi: art["image"] = mi.group(1)
        t = t.replace("</head>", '<script type="application/ld+json" id="article-schema">' + json.dumps(art) + "</script>\n</head>", 1)
    open(f, "w").write(t)
    urls.append((path, rec["date"]))

urls.sort(key=lambda u: (u[0] != "/", u[0]))
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     "\n".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{d}</lastmod></url>" for p, d in urls) + "\n</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
json.dump(state, open(STATE, "w"), indent=1, sort_keys=True)
print("ok", len(urls), "pages")
