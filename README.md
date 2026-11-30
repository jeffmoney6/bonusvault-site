# BonusVault (bonusvaultcodes.com)

English crypto casino bonus comparison site, hosted as a Cloudflare Worker with static assets.

- `public/` – the built site that is served (HTML, CSS, favicon, verification/IndexNow key files).
- `src/worker.js` – the Worker: per-casino country blocking, search-engine bot allowance, sitemap.xml/robots.txt, 301 redirect from old hosts to bonusvaultcodes.com.
- `wrangler.jsonc` – Worker config. Cloudflare builds and deploys automatically on every push to `main`.
- `tools/` – Python generators that build the pages in `public/`:
  - `scores.py` – BonusVault scores (single source of truth)
  - `build_reviews.py` – casino pages (`/stake/`, `/gamdom/`, …) + `assets/review.css`
  - `build_guides.py` (+ `new_guides.py`, `trust_pages.py`) – guides, comparisons, calculators, About/How we rate/Responsible gambling
  - `build_home.py` – homepage
  - `finalize.py` – adds canonical and favicon tags to every page

Rebuild order (from repo root):
```
python3 tools/build_reviews.py public
python3 tools/build_guides.py public
python3 tools/build_home.py public
python3 tools/finalize.py public
```
Note: after `build_reviews.py`, internal links on the four casino pages are rewritten to relative paths (`../`).

Rules: never target Sweden or countries where a casino is restricted; no VPN promotion; no fake reviews or ratings; scores are based only on each casino's published terms.
