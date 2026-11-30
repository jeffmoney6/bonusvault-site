# Post-processing for every page: canonical, favicon, og tags, month, "Updated" date and sitemap.
# lastmod per page only changes when the page's content changes (tracked in tools/lastmod.json).
import glob, os, sys, json, hashlib, datetime, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_config import MONTH

ROOT = sys.argv[1]
BASE = "https://bonusvaultcodes.com"
CASINOS = {"stake", "shuffle", "gamdom", "roobet"}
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
        img = rel if rel in CASINOS else "default"
        head_add.append(f'<meta property="og:image" content="{BASE}/assets/og/{img}.png">')
    if 'twitter:card' not in t:
        head_add.append('<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:site_name" content="BonusVault">')
        head_add.append('<meta name="twitter:card" content="summary_large_image">')
    if head_add:
        t = t.replace("</title>", "</title>\n" + "\n".join(head_add), 1)
    t = t.replace("{{MONTH}}", MONTH).replace("{MONTH}", MONTH).replace("{{UPDATED}}", "{UPDATED}")
    t = re.sub(r"<span>Updated [0-9][^<]*</span>", "<span>Updated {UPDATED}</span>", t)
    h = hashlib.sha256(t.encode()).hexdigest()
    rec = state.get(path)
    if not rec or rec["hash"] != h:
        rec = {"hash": h, "date": today}
        state[path] = rec
    t = t.replace("{UPDATED}", human(rec["date"]))
    open(f, "w").write(t)
    urls.append((path, rec["date"]))

urls.sort(key=lambda u: (u[0] != "/", u[0]))
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     "\n".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{d}</lastmod></url>" for p, d in urls) + "\n</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
json.dump(state, open(STATE, "w"), indent=1, sort_keys=True)
print("ok", len(urls), "pages")
