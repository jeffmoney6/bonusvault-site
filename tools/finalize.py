import glob, os, sys
ROOT = sys.argv[1]
BASE = "https://bonusvaultcodes.com"
for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True):
    rel = os.path.relpath(os.path.dirname(f), ROOT)
    path = "/" if rel == "." else f"/{rel}/"
    t = open(f).read()
    if 'rel="canonical"' not in t:
        t = t.replace("</title>", f'</title>\n<link rel="canonical" href="{BASE}{path}">', 1)
    if 'rel="icon"' not in t:
        t = t.replace("</title>", '</title>\n<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">', 1)
    open(f, "w").write(t)
print("ok")
