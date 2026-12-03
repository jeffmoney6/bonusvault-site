import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scores import total, ORDER

OUT = sys.argv[1]
g = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "guides.json")))

CASINOS = {
 "stake": dict(name="Stake", best="Best overall", big="200%", unit="deposit bonus", sub="First deposit, from $10",
   terms="New accounts. From $10. 40× on deposit + bonus. KYC level 2 first. 18+.", code="BONUSVAULT", copy="BONUSVAULT",
   url="/go/stake", facts=[("Wagering","40x dep. + bonus"),("Min. deposit","$10"),("KYC","Level 2 for bonus")],
   about="Huge sportsbook and casino in one account, 20+ coins.", tags="sports lowdep"),
 "gamdom": dict(name="Gamdom", best="Best rakeback", big="15%", unit="rakeback", sub="Instant, for your first 7 days",
   terms="New accounts. 15% rakeback for 7 days. No wagering. 18+.", code="dreambig", copy="dreambig",
   url="/go/gamdom", facts=[("Wagering","None"),("Lasts","7 days"),("KYC","On request")],
   about="Strong on esports and CS2, running since 2016.", tags="sports nowager esports"),
 "roobet": dict(name="Roobet", best="Best cashback", big="20%", unit="cashback", sub="On your first 7 days",
   terms="New accounts. From $5. Max $200/day, $1,400 total. No wagering. 18+.", code="vaulrbonus", copy="vaulrbonus",
   url="/go/roobet", facts=[("Wagering","None"),("Min. deposit","$5"),("KYC","On request")],
   about="Casino and sportsbook with weekly raffles.", tags="sports nowager lowdep"),
 "shuffle": dict(name="Shuffle", best="Biggest match", big="200%", unit="deposit match", sub="First deposit, from $100",
   terms="New accounts. From $100. 40× on deposit + bonus. KYC level 1 first. 18+.", code="BONUSVAULT", copy="BONUSVAULT",
   url="/go/shuffle", facts=[("Wagering","40x"),("Min. deposit","$100"),("KYC","Before bonus")],
   about="Crypto-first casino and sportsbook, fast payouts.", tags="sports"),
}

def ticket(rank, slug):
    c = CASINOS[slug]
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["facts"])
    return f'''
<article class="ticket" data-casino="{slug}" data-tags="{c["tags"]}">
  <div class="t-main">
    <div class="t-head">
      <span class="rank" aria-label="Rank {rank}">{rank}</span>
      <div>
        <h3><a href="{slug}/">{c["name"]}</a></h3>
        <p class="best">{c["best"]}. <a href="how-we-rate/">Score {total(slug)}/10</a></p>
      </div>
    </div>
    <div class="offer">
      <span class="big">{c["big"]}</span>
      <span class="unit">{c["unit"]}<small>{c["sub"]}</small></span>
    </div>
    <dl class="facts">{facts}</dl>
    <p class="t-terms">{c["terms"]} <a href="{slug}/">Full {c["name"]} guide</a></p>
  </div>
  <div class="t-stub">
    <span class="stub-label">Your code</span>
    <button class="code" data-code="{c["copy"]}" aria-label="Copy code {c["code"]}"><span>{c["code"]}</span><em>Copy</em></button>
    <a class="claim go-copy" href="{c["url"]}" data-code="{c["copy"]}" data-name="{c["name"]}" target="_blank" rel="sponsored nofollow noopener">Copy code &amp; go to {c["name"]}</a>
  </div>
</article>'''

tickets = "".join(ticket(i + 1, s) for i, s in enumerate(ORDER))

def hero_offer(slug):
    c = CASINOS[slug]
    return f'''<div class="hoffer" data-casino="{slug}">
        <div class="ho-top"><span class="ho-tag">Top pick: {c["name"]}</span><a href="{slug}/">Score {total(slug)}/10</a></div>
        <div class="ho-offer"><b>{c["big"]}</b><span>{c["unit"]}<small>{c["sub"]}</small></span></div>
        <div class="ho-code"><span>Code</span><button class="code" data-code="{c["copy"]}" aria-label="Copy code {c["code"]}"><span>{c["code"]}</span><em>Copy</em></button></div>
        <a class="claim go-copy" href="{c["url"]}" data-code="{c["copy"]}" data-name="{c["name"]}" target="_blank" rel="sponsored nofollow noopener">Copy code &amp; go to {c["name"]}</a>
        <p class="ho-terms">{c["terms"]}</p>
      </div>'''

hero_offers = "".join(hero_offer(s) for s in ORDER)
import sys as _s
_s.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_config import MONTH
MON_SHORT, YEAR = MONTH.split()[0][:3], MONTH.split()[1]

guide_links = "".join(
    f'<li{(" data-needs=%s" % chr(34)+g["needs"][k]+chr(34)) if k in g["needs"] else ""}><a href="{k}/">{t}</a></li>'
    for k, t in g["titles"].items())

table_rows = "".join(
    f'<tr data-casino="{s}"><th scope="row"><a href="{s}/">{CASINOS[s]["name"]}</a></th><td>{CASINOS[s]["big"]} {CASINOS[s]["unit"]}</td>'
    f'<td>{CASINOS[s]["facts"][0][1]}</td><td>{dict(CASINOS[s]["facts"]).get("KYC")}</td><td>{total(s)}</td></tr>'
    for s in ORDER)

ANALYTICS = """<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "4934c7cfb1ab488e8a4f767b491674e8"}'></script><!-- End Cloudflare Web Analytics -->"""


_FAQ_HOME = [
 ("How do I use a bonus code?","Click \"Copy code & go\" on the casino you want. It copies the code and opens the casino, where the code is usually added automatically. If not, paste it into the referral or promo field when you register. Codes normally can't be added after the account is created."),
 ("What is rakeback?","Rakeback gives you back a share of the casino's edge on every bet, win or lose. Unlike a deposit bonus, it usually has no wagering requirement."),
 ("What does a wagering requirement mean?","It's how many times you need to bet a bonus before you can withdraw it. 40x on a $100 bonus means $4,000 in bets."),
 ("Do I need to verify my identity?","It depends on the casino. Some verify you before the bonus is credited, others only on request or before larger withdrawals."),
 ("Why can't I see some casinos?","Casinos that don't accept players from your country are hidden. Using a VPN to get around this breaks the casinos' rules and can lead to closed accounts and lost winnings."),
]
_BASE = "https://bonusvaultcodes.com/"
HOME_SCHEMA = "".join('<script type="application/ld+json">' + json.dumps(s) + '</script>\n' for s in [
 {"@context":"https://schema.org","@type":"WebSite","@id":_BASE+"#website","name":"BonusVault","url":_BASE,"publisher":{"@id":_BASE+"#org"},"inLanguage":"en"},
 {"@context":"https://schema.org","@type":"Organization","@id":_BASE+"#org","name":"BonusVault","url":_BASE,"logo":{"@type":"ImageObject","url":_BASE+"assets/logo.png","width":600,"height":600},"email":"contact@bonusvaultcodes.com","description":"Independent comparison site for crypto casino and sportsbook bonus codes."},
 {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in _FAQ_HOME]},
])

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>BonusVault – Crypto Casino Bonus Codes Compared</title>
<meta name="description" content="Bonus codes for Stake, Gamdom, Roobet and Shuffle, compared side by side: welcome offers, wagering, minimum deposit and KYC. 18+ only.">
<meta property="og:title" content="BonusVault – Crypto Casino Bonus Codes Compared">
<meta property="og:description" content="Bonus codes for Stake, Gamdom, Roobet and Shuffle, compared side by side.">
<meta property="og:type" content="website">
{HOME_SCHEMA}<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;800;900&family=Courier+Prime:wght@700&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{{
  --paper:#EEF1EA; --paper2:#E3E8DF; --ink:#17213A; --muted:#566079; --line:#C9D0C4;
  --ticket:#FFD84D; --ticket-edge:#E9BE2C; --stamp:#C7362C; --white:#FBFCF8;
}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}*{{transition:none!important;animation:none!important}}}}
body{{background:var(--paper);color:var(--ink);font:400 16.5px/1.6 "Public Sans",system-ui,sans-serif}}
a{{color:inherit}}
:focus-visible{{outline:3px solid var(--stamp);outline-offset:2px}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 22px}}
.disp{{font-family:"Big Shoulders Display",sans-serif}}

.agebar{{background:var(--ink);color:#DDE3EE;font-size:13px;text-align:center;padding:7px 16px}}
.agebar strong{{color:var(--ticket)}}

header{{border-bottom:2px solid var(--ink)}}
.bar{{display:flex;align-items:center;justify-content:space-between;height:66px;gap:20px}}
.logo{{display:flex;align-items:center;gap:10px;text-decoration:none;font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:27px;letter-spacing:.2px}}
.logo svg{{flex:none}}
nav{{display:flex;gap:22px;font-size:14.5px;font-weight:600}}
nav a{{text-decoration:none}}
nav a:hover{{text-decoration:underline;text-underline-offset:4px}}

/* HERO */
.hero{{display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center;padding-top:64px;padding-bottom:56px}}
.hero h1{{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:clamp(46px,7vw,84px);line-height:.93;letter-spacing:-.5px}}
.hero p{{font-size:18px;color:var(--muted);max-width:30em;margin-top:20px}}
.hero .go{{display:inline-block;margin-top:26px;background:var(--ink);color:var(--white);text-decoration:none;font-weight:700;padding:14px 22px;border-radius:6px}}
.hero .go:hover{{background:#24304F}}
.hoffers{{margin-top:24px;max-width:440px}}
.hoffer{{background:var(--ticket);border:2px solid var(--ink);border-radius:8px;padding:16px 18px;box-shadow:0 1px 0 var(--ticket-edge),0 14px 28px -18px rgba(23,33,58,.45)}}
.hoffer + .hoffer{{display:none}}
.ho-top{{display:flex;justify-content:space-between;align-items:center;font-size:13.5px;font-weight:700}}
.ho-top a{{font-weight:600}}
.ho-offer{{display:flex;align-items:flex-end;gap:12px;margin:6px 0 10px}}
.ho-offer b{{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:64px;line-height:.85}}
.ho-offer span{{font-weight:700;font-size:16px;line-height:1.2}}
.ho-offer small{{display:block;font-weight:500;font-size:13px}}
.ho-code{{display:flex;align-items:center;gap:10px;margin-bottom:10px;font-size:13px;font-weight:600}}
.ho-code .code{{flex:1}}
.ho-terms{{font-size:12.5px!important;color:var(--ink)!important;margin-top:8px!important}}
.hero .go2{{display:inline-block;margin-top:14px;font-weight:700;text-underline-offset:4px}}

.hero-tix{{position:relative;height:370px}}
.htix{{position:absolute;width:330px;height:150px;background:var(--ticket);border-radius:6px;display:grid;grid-template-columns:1fr 92px;box-shadow:0 1px 0 var(--ticket-edge),0 14px 28px -18px rgba(23,33,58,.45)}}
.htix .l{{padding:18px 20px}}
.htix .r{{border-left:2px dashed rgba(23,33,58,.45);display:flex;align-items:center;justify-content:center}}
.htix .r span{{writing-mode:vertical-rl;transform:rotate(180deg);font-family:"Courier Prime",monospace;font-weight:700;font-size:15px;letter-spacing:2px}}
.htix b{{display:block;font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:58px;line-height:.9}}
.htix i{{font-style:normal;font-size:14px;font-weight:600}}
.htix small{{display:block;font-size:12px;color:#5b4a10;margin-top:6px}}
.htix.a{{top:0;left:30px;transform:rotate(-6deg);background:#FFE58A}}
.htix.b{{top:105px;left:110px;transform:rotate(3deg)}}
.htix.c{{top:210px;left:10px;transform:rotate(-1.5deg);background:#FFF1B8}}
.stamp{{position:absolute;right:0;bottom:-6px;width:118px;height:118px;border:3px solid var(--stamp);color:var(--stamp);border-radius:50%;display:flex;align-items:center;justify-content:center;text-align:center;font-family:"Big Shoulders Display",sans-serif;font-weight:800;font-size:19px;line-height:1.05;transform:rotate(12deg);opacity:.9}}

/* LIST */
.section{{padding:56px 0}}
.section + .section{{border-top:2px solid var(--ink)}}
h2{{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:clamp(34px,4.6vw,50px);line-height:1;letter-spacing:-.2px}}
.intro{{color:var(--muted);max-width:40em;margin-top:10px}}
.intro a{{font-weight:600}}

.filters{{display:flex;flex-wrap:wrap;gap:8px;margin:26px 0 22px}}
.filters button{{font:600 14px "Public Sans",sans-serif;color:var(--ink);background:transparent;border:2px solid var(--ink);border-radius:999px;padding:7px 15px;cursor:pointer}}
.filters button[aria-pressed="true"]{{background:var(--ink);color:var(--white)}}

.tickets{{display:grid;gap:18px}}
.ticket{{display:grid;grid-template-columns:1fr 250px;background:var(--white);border:2px solid var(--ink);border-radius:8px;position:relative}}
.ticket:first-child{{background:#FFFBEA}}
.t-main{{padding:22px 26px;display:grid;grid-template-columns:1fr auto;gap:10px 28px;align-items:center}}
.t-head{{display:flex;gap:14px;align-items:center;grid-column:1}}
.rank{{width:46px;height:46px;flex:none;border-radius:50%;border:2px solid var(--ink);display:flex;align-items:center;justify-content:center;font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:26px}}
.ticket:first-child .rank{{background:var(--ticket);}}
.t-head h3{{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:32px;line-height:1}}
.t-head h3 a{{text-decoration:none}}
.t-head h3 a:hover{{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}}
.best{{font-size:14px;color:var(--muted);margin-top:3px}}
.offer{{grid-column:2;grid-row:1 / span 2;display:flex;align-items:center;gap:10px;justify-self:end}}
.big{{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:76px;line-height:.85;letter-spacing:-1px}}
.unit{{font-weight:700;font-size:17px;line-height:1.2;max-width:9em}}
.unit small{{display:block;font-weight:400;font-size:13px;color:var(--muted);margin-top:3px}}
.facts{{grid-column:1;display:flex;flex-wrap:wrap;gap:6px 22px;margin-top:4px}}
.facts div{{display:flex;gap:6px;font-size:14px}}
.facts dt{{color:var(--muted)}}
.facts dd{{font-weight:700}}
.t-terms{{grid-column:1 / -1;font-size:12.5px;color:var(--muted);border-top:1px solid var(--line);padding-top:10px;margin-top:4px}}
.t-terms a{{font-weight:600;color:var(--ink)}}

.t-stub{{background:var(--ticket);border-left:2px dashed var(--ink);border-radius:0 6px 6px 0;padding:20px;display:flex;flex-direction:column;justify-content:center;gap:10px;position:relative}}
.t-stub::before,.t-stub::after{{content:"";position:absolute;left:-12px;width:22px;height:22px;border-radius:50%;background:var(--paper);border:2px solid var(--ink)}}
.t-stub::before{{top:-12px;clip-path:inset(50% 0 0 0)}}
.t-stub::after{{bottom:-12px;clip-path:inset(0 0 50% 0)}}
.stub-label{{font-size:13px;font-weight:600}}
.code{{display:flex;align-items:center;justify-content:space-between;gap:10px;background:var(--white);border:2px solid var(--ink);border-radius:6px;padding:9px 12px;cursor:pointer;font:inherit;color:var(--ink);width:100%}}
.code span{{font-family:"Courier Prime",monospace;font-weight:700;font-size:18px;letter-spacing:1px}}
.code em{{font-style:normal;font-size:12.5px;font-weight:700;text-decoration:underline;text-underline-offset:3px}}
.code.done em{{color:var(--stamp)}}
.claim{{display:block;text-align:center;background:var(--ink);color:var(--white);text-decoration:none;font-weight:700;padding:12px;border-radius:6px}}
.claim:hover{{background:#24304F}}

/* HOW */
.steps{{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin-top:26px;counter-reset:s}}
.steps li{{counter-increment:s;border-top:2px solid var(--ink);padding-top:14px}}
.steps li::before{{content:counter(s);font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:44px;line-height:1;display:block;margin-bottom:6px}}
.steps h3{{font-size:17px;margin-bottom:4px}}
.steps p{{color:var(--muted);font-size:15px}}

/* TABLE */
.tablewrap{{overflow-x:auto;margin-top:22px}}
table{{width:100%;border-collapse:collapse;font-size:15px;min-width:560px}}
th,td{{text-align:left;padding:12px 10px;border-bottom:1px solid var(--line)}}
thead th{{border-bottom:2px solid var(--ink);font-size:13.5px;color:var(--muted);font-weight:600}}
tbody th a{{font-weight:700}}

/* GUIDES */
.guides{{columns:3;column-gap:34px;margin-top:22px;list-style:none}}
.guides li{{break-inside:avoid;border-bottom:1px solid var(--line)}}
.guides a{{display:block;padding:11px 0;text-decoration:none;font-weight:600}}
.guides a:hover{{text-decoration:underline;text-underline-offset:4px}}

/* FAQ */
details{{border-bottom:1px solid var(--line);padding:14px 0}}
summary{{cursor:pointer;font-weight:700;list-style:none;display:flex;justify-content:space-between;gap:20px}}
summary::-webkit-details-marker{{display:none}}
summary::after{{content:"+";font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:26px;line-height:.8}}
details[open] summary::after{{content:"–"}}
details p{{color:var(--muted);margin-top:8px;max-width:46em}}
.faq{{margin-top:16px}}

.rg{{background:var(--ink);color:#DDE3EE;border-radius:8px;padding:26px 28px;display:grid;grid-template-columns:auto 1fr;gap:22px;align-items:center}}
.rg .age{{width:64px;height:64px;border-radius:50%;border:3px solid var(--ticket);color:var(--ticket);display:flex;align-items:center;justify-content:center;font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:24px}}
.rg h2{{font-size:30px;color:var(--white)}}
.rg p{{margin-top:6px;font-size:15px}}
.rg a{{color:var(--ticket)}}

footer{{border-top:2px solid var(--ink);padding:30px 0 50px;font-size:13.5px;color:var(--muted)}}
footer .links{{display:flex;flex-wrap:wrap;gap:8px 20px;margin-bottom:12px;font-weight:600;color:var(--ink)}}
footer p{{max-width:52em;margin-top:8px}}

.toast{{position:fixed;left:50%;bottom:22px;transform:translate(-50%,120px);background:var(--ink);color:var(--white);font-weight:700;padding:11px 18px;border-radius:6px;transition:transform .25s}}
.toast.show{{transform:translate(-50%,0)}}

@media (max-width:900px){{
  .hero{{grid-template-columns:1fr;padding-top:26px;gap:30px}}
  .hero-tix{{display:none}}
  .hero p{{font-size:16px;margin-top:12px}}
  .hero-tix{{height:370px;max-width:420px}}
  nav a:not(.keep){{display:none}}
  .ticket{{grid-template-columns:1fr}}
  .t-main{{grid-template-columns:1fr}}
  .offer{{grid-column:1;grid-row:auto;justify-self:start}}
  .t-stub{{border-left:none;border-top:2px dashed var(--ink);border-radius:0 0 6px 6px}}
  .t-stub::before,.t-stub::after{{top:-12px;bottom:auto}}
  .t-stub::before{{left:-12px;clip-path:inset(0 0 0 50%)}}
  .t-stub::after{{left:auto;right:-12px;clip-path:inset(0 50% 0 0)}}
  .steps{{grid-template-columns:1fr}}
  .guides{{columns:1}}
}}
@media (max-width:420px){{.htix{{width:280px}}.htix.b{{left:60px}}.stamp{{display:none}}}}
</style>
</head>
<body>
<div class="agebar"><strong>18+ only.</strong> Not intended for users in countries where online gambling is prohibited or where these casinos don't accept players.</div>

<header>
  <div class="wrap bar">
    <a class="logo" href="./" aria-label="BonusVault home">
      <svg width="34" height="24" viewBox="0 0 34 24" aria-hidden="true"><path d="M2 2h30v6a4 4 0 0 0 0 8v6H2v-6a4 4 0 0 0 0-8z" fill="#FFD84D" stroke="#17213A" stroke-width="2.2" stroke-linejoin="round"/><path d="M23 4v16" stroke="#17213A" stroke-width="2" stroke-dasharray="2.5 2.5"/></svg>
      BonusVault
    </a>
    <nav aria-label="Main">
      <a class="keep" href="#codes">Codes</a>
      <a href="#how">How it works</a>
      <a href="#guides">Guides</a>
      <a href="how-we-rate/">How we rate</a>
    </nav>
  </div>
</header>

<main>
  <div class="wrap hero">
    <div>
      <h1>Crypto casino bonus codes, checked and compared.</h1>
      <p>The welcome offers at Stake, Gamdom, Roobet and Shuffle side by side, with the wagering, minimum deposit and KYC rules that come with them.</p>
      <div class="hoffers">{hero_offers}</div>
      <a class="go2" href="#codes">Compare all <span data-count>4</span> codes</a>
    </div>
    <div class="hero-tix" aria-hidden="true">
      <div class="htix a" data-casino="gamdom"><div class="l"><b>15%</b><i>rakeback, no wagering</i><small>Gamdom</small></div><div class="r"><span>dreambig</span></div></div>
      <div class="htix b" data-casino="stake"><div class="l"><b>200%</b><i>first deposit bonus</i><small>Stake</small></div><div class="r"><span>BONUSVAULT</span></div></div>
      <div class="htix c" data-casino="roobet"><div class="l"><b>20%</b><i>cashback, 7 days</i><small>Roobet</small></div><div class="r"><span>vaulrbonus</span></div></div>
      <div class="stamp">Checked<br>{MON_SHORT}<br>{YEAR}</div>
    </div>
  </div>

  <section class="section" id="codes">
    <div class="wrap">
      <h2>This month's codes</h2>
      <p class="intro">Ranked by our <a href="how-we-rate/">BonusVault score</a>. The offer on the casino's own sign-up page always applies, and it can vary by country.</p>
      <div class="filters" role="group" aria-label="Filter casinos">
        <button aria-pressed="true" data-f="all">All</button>
        <button aria-pressed="false" data-f="sports">Sportsbook</button>
        <button aria-pressed="false" data-f="nowager">No wagering</button>
        <button aria-pressed="false" data-f="lowdep">Low minimum deposit</button>
        <button aria-pressed="false" data-f="esports">Esports</button>
      </div>
      <div class="tickets">{tickets}
      </div>
    </div>
  </section>

  <section class="section" id="how">
    <div class="wrap">
      <h2>How to use a code</h2>
      <ol class="steps">
        <li><h3>Pick a casino</h3><p>Compare the offers above and choose the one that fits how you play.</p></li>
        <li><h3>Sign up with the code</h3><p>"Copy code &amp; go" copies the code and opens the casino. Paste it into the referral field if it isn't already filled in – it can't be added after sign-up.</p></li>
        <li><h3>Deposit and activate</h3><p>Make your first crypto deposit and switch on the welcome offer if the casino asks you to.</p></li>
      </ol>
    </div>
  </section>

  <section class="section" id="compare">
    <div class="wrap">
      <h2>Side by side</h2>
      <div class="tablewrap">
        <table>
          <thead><tr><th scope="col">Casino</th><th scope="col">Welcome offer</th><th scope="col">Wagering</th><th scope="col">KYC</th><th scope="col">Score</th></tr></thead>
          <tbody>{table_rows}</tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section" id="guides">
    <div class="wrap">
      <h2>Guides and calculators</h2>
      <ul class="guides">{guide_links}</ul>
    </div>
  </section>

  <section class="section" id="faq">
    <div class="wrap">
      <h2>Questions</h2>
      <div class="faq">
        <details><summary>How do I use a bonus code?</summary><p>Click "Copy code &amp; go" on the casino you want. It copies the code and opens the casino, where the code is usually added automatically. If not, paste it into the referral or promo field when you register. Codes normally can't be added after the account is created.</p></details>
        <details><summary>What is rakeback?</summary><p>Rakeback gives you back a share of the casino's edge on every bet, win or lose. Unlike a deposit bonus, it usually has no wagering requirement. Try the <a href="rakeback-calculator/">rakeback calculator</a>.</p></details>
        <details><summary>What does a wagering requirement mean?</summary><p>It's how many times you need to bet a bonus before you can withdraw it. 40x on a $100 bonus means $4,000 in bets. Work it out with the <a href="wagering-calculator/">wagering calculator</a>.</p></details>
        <details><summary>Do I need to verify my identity?</summary><p>It depends on the casino. Some verify you before the bonus is credited, others only on request or before larger withdrawals. See <a href="crypto-casino-kyc/">crypto casino KYC</a>.</p></details>
        <details><summary>Why can't I see some casinos?</summary><p>Casinos that don't accept players from your country are hidden. Using a VPN to get around this breaks the casinos' rules and can lead to closed accounts and lost winnings.</p></details>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="rg">
        <span class="age">18+</span>
        <div>
          <h2>Play for fun, not to make money</h2>
          <p>Set a budget, never chase losses, and use the deposit limits and self-exclusion tools in your casino account. Free help: <a href="https://www.begambleaware.org" target="_blank" rel="noopener">BeGambleAware.org</a>, <a href="https://www.gamblersanonymous.org" target="_blank" rel="noopener">Gamblers Anonymous</a>. More on our <a href="responsible-gambling/">responsible gambling</a> page.</p>
        </div>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <div class="links"><a href="about/">About BonusVault</a><a href="how-we-rate/">How we rate</a><a href="affiliate-disclosure/">Affiliate disclosure</a><a href="privacy-policy/">Privacy policy</a><a href="contact/">Contact</a><a href="responsible-gambling/">Responsible gambling</a></div>
    <p><strong>Affiliate disclosure:</strong> BonusVault may earn a commission when you sign up through our links. It doesn't cost you anything and doesn't change the offer you get.</p>
    <p>BonusVault is an independent comparison site and doesn't offer gambling services. Bonus terms are set by each casino and can change at any time.</p>
    <p>© 2026 BonusVault</p>
  </div>
</footer>

<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
document.querySelectorAll('.go-copy').forEach(function(a){{a.addEventListener('click',function(){{var c=a.getAttribute('data-code'),n=a.getAttribute('data-name'),t=document.getElementById('toast');try{{navigator.clipboard.writeText(c)}}catch(e){{}}a.textContent='Code copied – continue to '+n;if(t){{t.textContent='Code '+c+' copied';t.classList.add('show');setTimeout(function(){{t.classList.remove('show')}},2200)}}}})}});
document.querySelectorAll('.code').forEach(function(b){{
  b.addEventListener('click',function(){{
    var code=b.getAttribute('data-code'), t=document.getElementById('toast');
    function done(){{b.classList.add('done');b.querySelector('em').textContent='Copied';t.textContent='Code '+code+' copied';t.classList.add('show');setTimeout(function(){{t.classList.remove('show');b.classList.remove('done');b.querySelector('em').textContent='Copy'}},1800)}}
    try{{navigator.clipboard.writeText(code).then(done,done)}}catch(e){{done()}}
  }});
}});
document.querySelectorAll('.filters button').forEach(function(b){{
  b.addEventListener('click',function(){{
    document.querySelectorAll('.filters button').forEach(function(x){{x.setAttribute('aria-pressed','false')}});
    b.setAttribute('aria-pressed','true');
    var f=b.getAttribute('data-f');
    document.querySelectorAll('.ticket').forEach(function(c){{
      var tags=(c.getAttribute('data-tags')||'').split(' ');
      c.hidden=!(f==='all'||tags.indexOf(f)>-1);
    }});
  }});
}});
</script>
{ANALYTICS}
</body>
</html>
"""
open(os.path.join(OUT, "index.html"), "w").write(HTML)
print("ok")
