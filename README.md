# BonusVault (bonusvaultcodes.com)

English crypto casino bonus comparison site, hosted as a Cloudflare Worker with static assets.

- `public/` – the built site that is served (HTML, CSS, favicon, verification/IndexNow key files).
- `src/worker.js` – the Worker: per-casino country blocking, search-engine bot allowance, robots.txt, 301 redirect from old hosts to bonusvaultcodes.com. `sitemap.xml` is a static file built by `finalize.py`.
- `wrangler.jsonc` – Worker config. Cloudflare builds and deploys automatically on every push to `main`.
- `tools/` – Python generators that build the pages in `public/`:
  - `scores.py` – BonusVault scores (single source of truth)
  - `build_reviews.py` – casino pages (`/stake/`, `/gamdom/`, …) + `assets/review.css`
  - `build_guides.py` (+ `new_guides.py`, `stake_pages.py`, `trust_pages.py`) – guides, comparisons, calculators, Stake long-tail pages, trust pages (About, How we rate, Affiliate disclosure, Privacy, Contact, Responsible gambling)
  - `site_config.py` – `MONTH` used in titles. Change it once a month and rebuild.
  - `public/assets/og/` – designed social preview images (one per page, `default.png` as fallback, alt texts in `tools/og_alt.json`). `og_images.py` only creates an image if one is missing.
  - `build_home.py` – homepage
  - `finalize.py` – canonical, favicon and og tags, fills in the month and "Updated" date, writes `sitemap.xml`. `lastmod` per page only changes when the page content changes (`tools/lastmod.json`).

Rebuild order (from repo root):
```
python3 tools/build_reviews.py public
python3 tools/build_guides.py public
python3 tools/build_home.py public
python3 tools/og_images.py public
python3 tools/finalize.py public
```
New Stake-only pages must also be added to `GUIDE_NEEDS` in `src/worker.js`, so they're hidden where Stake isn't available.

Rules: never target Sweden or countries where a casino is restricted; no VPN promotion; no fake reviews or ratings; scores are based only on each casino's published terms.
