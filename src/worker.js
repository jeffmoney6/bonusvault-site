// BonusVault – per-casino country blocking.
// Each casino has its own list of restricted countries (from the casinos' terms).
// A visitor only sees the casinos that accept players from their country.
// Always re-check against each casino's own "restricted countries" list.

// Blocked for everyone, whatever the casino (Sweden + sanctioned countries).
const ALWAYS_BLOCKED = new Set(["SE", "KP", "IR", "SY", "CU"]);

const CASINO_BLOCKED = {
  stake: new Set([
    "US", "GB", "AU", "BR", "DE", "FR", "IT", "ES", "NL", "DK", "PT", "BE", "AT",
    "CZ", "CY", "GR", "BY", "LT", "RS", "SK", "CH", "CW",
    "CN", "IQ", "IL", "PK", "PH",
    // Stake runs separate locally licensed sites here (stake.mx, stake.com.co, stake.pe, Argentina), so stake.com is restricted.
    "MX", "CO", "PE", "AR"
  ]),
  shuffle: new Set([
    "US", "GB", "AU", "DE", "NL", "PT", "ES", "SG", "CY", "CW", "KY", "VG"
  ]),
  gamdom: new Set([
    "US", "GB", "AU", "AT", "BE", "DK", "FR", "DE", "GR", "HU", "NL", "PT", "RS",
    "SK", "SI", "ES", "AW", "BQ", "CW", "GF", "PF", "GI", "MM", "PR", "RE"
  ]),
  roobet: new Set([
    "US", "GB", "AU", "BE", "DK", "DE", "NL", "ES", "PT", "PL", "SK", "HU", "LT",
    "LV", "MT", "CY", "GI", "FR", "IT", "AL", "BR", "AW", "BQ", "CW", "SX",
    "IQ", "IL", "MM", "SS", "YE", "ZW", "NI"
  ])
};
// Ontario (Canada) is restricted by Stake, Shuffle and Roobet.
const ONTARIO_BLOCKED = new Set(["stake", "shuffle", "roobet"]);
// Alberta opened a regulated iGaming market on 13 July 2026 (grey-market cut-off 13 October 2026).
// Stake moved Albertans to its locally licensed Stake Canada site; treat Alberta as closed for all four.
const ALBERTA_BLOCKED = new Set(["stake", "shuffle", "gamdom", "roobet"]);

const CASINOS = Object.keys(CASINO_BLOCKED);
// Affiliate links. Pages link to /go/<casino>; the Worker counts the click and redirects.
const GO = {
  stake: "https://stake.com/?c=BONUSVAULT",
  shuffle: "https://shuffle.com?r=BONUSVAULT",
  gamdom: "https://gamdom.com/r/dreambig",
  roobet: "https://roobet.com/?ref=vaulrbonus"
};
const GUIDE_NEEDS = {"stake-vs-roobet": ["stake", "roobet"], "stake-vs-shuffle": ["stake", "shuffle"], "no-wagering-casino-bonuses": ["gamdom", "roobet"], "rakeback-explained": ["gamdom"], "cs2-esports-betting-crypto": ["gamdom", "stake"], "stake-weekly-bonus-calculator": ["stake"], "stake-promo-code-existing-users": ["stake"], "where-to-enter-stake-promo-code": ["stake"], "how-to-claim-gamdom-bonus": ["gamdom"], "how-to-claim-roobet-bonus": ["roobet"], "how-to-claim-shuffle-bonus": ["shuffle"], "gamdom-rakeback-calculator": ["gamdom"], "stake-welcome-bonus-explained": ["stake"], "is-stake-legit": ["stake"], "roobet-cashback": ["roobet"], "stake-shuffle-minimum-deposit": ["stake", "shuffle"], "stake-promo-code-canada": ["stake"]};

const BLOCK_PAGE = `<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Not available in your region</title>
<style>body{background:#0b0d12;color:#e9ecf2;font-family:system-ui,sans-serif;display:flex;align-items:center;justify-content:center;min-height:100vh;margin:0;text-align:center;padding:20px}
h1{font-size:24px;margin-bottom:8px}p{color:#8e96a8;max-width:440px}a{color:#f5c451}</style></head>
<body><div><h1>Not available in your region</h1>
<p>This page is not available in your country because the casino does not accept players from your location.</p></div></body></html>`;

function blocked(status = 451) {
  return new Response(BLOCK_PAGE, { status, headers: { "content-type": "text/html;charset=UTF-8" } });
}

// Search engine crawlers (Google, Bing) crawl from the US. Let them through so the
// site can be indexed – checked by user agent AND network, so visitors can't fake it.
function isSearchBot(request) {
  const ua = request.headers.get("user-agent") || "";
  const org = (request.cf && request.cf.asOrganization) || "";
  if (/google/i.test(ua) && /Google/i.test(org)) return true;
  if (/bing|msnbot|microsoft/i.test(ua) && /Microsoft/i.test(org)) return true;
  return false;
}

function allowedCasinos(cf) {
  const country = cf && cf.country;
  if (!country || ALWAYS_BLOCKED.has(country)) return [];
  const ontario = country === "CA" && cf.regionCode === "ON";
  const alberta = country === "CA" && cf.regionCode === "AB";
  return CASINOS.filter(c => !CASINO_BLOCKED[c].has(country) && !(ontario && ONTARIO_BLOCKED.has(c)) && !(alberta && ALBERTA_BLOCKED.has(c)));
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    // Move everything to the main domain: old workers.dev address and www -> https://bonusvaultcodes.com
    const MAIN = "bonusvaultcodes.com";
    if (url.hostname !== MAIN) {
      return Response.redirect("https://" + MAIN + url.pathname + url.search, 301);
    }
    const origin = url.origin;
    const path = url.pathname;

    if (path === "/robots.txt") {
      return new Response(`User-agent: *\nAllow: /\nDisallow: /go/\n\nSitemap: ${origin}/sitemap.xml\n`, {
        headers: { "content-type": "text/plain;charset=UTF-8" }
      });
    }
    // Sitemap is a static file built by tools/finalize.py (real lastmod per page).
    if (path === "/sitemap.xml") {
      return env.ASSETS.fetch(request);
    }
    // IndexNow key file – must be reachable for Bing/IndexNow.
    if (url.pathname === "/654af9cf2b84bc47db02d4ce176cecf4.txt") {
      return env.ASSETS.fetch(request);
    }
    // Google Search Console verification file – must be reachable for Google's checker.
    if (/^\/google[0-9a-f]+(\.html)?$/.test(path)) {
      return env.ASSETS.fetch(request);
    }
    // Static files (CSS, images) are harmless on their own.
    if (path.startsWith("/assets/")) {
      return env.ASSETS.fetch(request);
    }

    // /go/<casino>: count the click (casino + day only, no IP, no cookies) and redirect.
    const go = path.match(/^\/go\/(stake|shuffle|gamdom|roobet)\/?$/);
    if (go) {
      const casino = go[1];
      const noindex = { "x-robots-tag": "noindex, nofollow", "cache-control": "no-store", "referrer-policy": "no-referrer-when-downgrade" };
      if (isSearchBot(request)) return new Response(null, { status: 302, headers: { location: GO[casino], ...noindex } });
      if (!allowedCasinos(request.cf).includes(casino)) {
        return new Response(null, { status: 302, headers: { location: "/", ...noindex } });
      }
      if (env.CLICKS) {
        const key = `clicks:${casino}:${new Date().toISOString().slice(0, 10)}`;
        const bump = env.CLICKS.get(key).then(v => env.CLICKS.put(key, String((parseInt(v, 10) || 0) + 1)));
        if (ctx) ctx.waitUntil(bump.catch(() => {})); else await bump.catch(() => {});
      }
      return new Response(null, { status: 302, headers: { location: GO[casino], ...noindex } });
    }

    if (isSearchBot(request)) {
      return env.ASSETS.fetch(request);
    }

    const allowed = allowedCasinos(request.cf);
    if (allowed.length === 0) return blocked();

    // Casino page: only for countries that casino accepts.
    const m = path.match(/^\/(stake|shuffle|gamdom|roobet)(\/|\/index\.html)?$/);
    if (m && !allowed.includes(m[1])) return blocked();
    // Guide pages tied to specific casinos: show only if at least one is allowed.
    const gm = path.match(/^\/([a-z-]+)(\/|\/index\.html)?$/);
    if (gm && GUIDE_NEEDS[gm[1]] && !GUIDE_NEEDS[gm[1]].some(c => allowed.includes(c))) return blocked();

    const res = await env.ASSETS.fetch(request);
    const type = res.headers.get("content-type") || "";
    if (!type.includes("text/html")) return res;

    // Remove casinos this visitor can't use from the page.
    let rw = new HTMLRewriter();
    for (const c of CASINOS) {
      if (!allowed.includes(c)) {
        rw = rw.on(`[data-casino="${c}"]`, { element(e) { e.remove(); } });
      }
    }
    rw = rw.on("[data-needs]", {
      element(e) {
        const needs = (e.getAttribute("data-needs") || "").split(",");
        if (!needs.some(n => allowed.includes(n.trim()))) e.remove();
      }
    });
    rw = rw.on("[data-count]", { element(e) { e.setInnerContent(String(allowed.length)); } });
    const out = rw.transform(res);
    const headers = new Headers(out.headers);
    headers.set("cache-control", "private, no-store");
    headers.append("vary", "cf-ipcountry");
    return new Response(out.body, { status: out.status, headers });
  }
};
