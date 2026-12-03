import json, os, sys, html
sys.path.insert(0, os.path.dirname(__file__))

OUT = sys.argv[1]

LOGO_SVG = '<svg width="34" height="24" viewBox="0 0 34 24" aria-hidden="true"><path d="M2 2h30v6a4 4 0 0 0 0 8v6H2v-6a4 4 0 0 0 0-8z" fill="#FFD84D" stroke="#17213A" stroke-width="2.2" stroke-linejoin="round"/><path d="M23 4v16" stroke="#17213A" stroke-width="2" stroke-dasharray="2.5 2.5"/></svg>'

C = {
 "stake":  dict(name="Stake",  code="BONUSVAULT", copy="BONUSVAULT", url="/go/stake", big="200%", offer="First deposit bonus", terms="New accounts. From $10. 40× on deposit + bonus. KYC level 2 first. 18+."),
 "shuffle":dict(name="Shuffle",code="BONUSVAULT", copy="BONUSVAULT", url="/go/shuffle", big="200%", offer="First deposit match", terms="New accounts. From $100. 40× on deposit + bonus. KYC level 1 first. 18+."),
 "gamdom": dict(name="Gamdom", code="dreambig",   copy="dreambig",   url="/go/gamdom",   big="15% <small>rakeback</small>", offer="Instant rakeback for 7 days", terms="New accounts. 15% rakeback for 7 days. No wagering. 18+."),
 "roobet": dict(name="Roobet", code="vaulrbonus", copy="vaulrbonus", url="/go/roobet", big="20% <small>cashback</small>", offer="Cashback on your first 7 days", terms="New accounts. From $5. Max $200/day, $1,400 total. No wagering. 18+."),
}

def box(slug):
    c = C[slug]
    return f'''<div class="box" data-casino="{slug}">
  <div><div class="label" style="font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.6px;font-weight:600">{c["name"]}</div>
    <div class="big">{c["big"]}</div><div class="offer-l">{c["offer"]}</div><div class="terms">{c["terms"]}</div></div>
  <div class="cta"><div class="code">Code <b>{c["code"]}</b><button class="copy" data-code="{c["copy"]}">COPY</button></div>
    <a class="btn go-copy" href="{c["url"]}" data-code="{c["copy"]}" data-name="{c["name"]}" target="_blank" rel="sponsored nofollow noopener">Copy code &amp; go to {c["name"]}</a>
    <a href="../{slug}/" style="text-align:center;font-size:13px;text-decoration:none">Full {c["name"]} code guide</a></div>
</div>'''

def faqhtml(faq):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)

def page(slug, title, desc, h1, lead, body, faq, crumb):
    schema = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
    navl = "".join(f'<a data-casino="{s}" href="../{s}/">{C[s]["name"]}</a>' for s in C)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{html.escape(html.unescape(desc))}">
<meta property="og:title" content="{html.escape(html.unescape(title))}">
<meta property="og:description" content="{html.escape(html.unescape(desc))}">
<meta property="og:type" content="article">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;800;900&family=Courier+Prime:wght@700&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/review.css">
<script type="application/ld+json">{json.dumps(schema)}</script>
</head>
<body>
<div class="notice"><b>18+ only.</b> Not intended for users in countries where online gambling is prohibited or where the listed casinos do not accept players. Gamble responsibly.</div>
<header><div class="wrap wide bar">
<a class="logo" href="../">{LOGO_SVG}BonusVault</a>
<nav><a class="home" href="../">All offers</a>{navl}</nav>
</div></header>
<main class="wrap">
<div class="crumbs"><a href="../">BonusVault</a> › {crumb}</div>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="byline"><span>By the <a href="../about/">BonusVault editorial team</a></span><span>Updated {{UPDATED}}</span></div>
{body}
<h2>FAQ</h2>
{faqhtml(faq)}
<h2>More guides</h2>
<div class="others">{{GUIDE_LINKS_PLACEHOLDER}}</div>
<div class="note" style="margin-top:34px"><b>Gamble responsibly.</b> Gambling should be entertainment, not a way to make money. Set a budget and use deposit limits. Need help? Visit <a href="https://www.begambleaware.org" target="_blank" rel="noopener">BeGambleAware.org</a> or <a href="https://www.gamblersanonymous.org" target="_blank" rel="noopener">Gamblers Anonymous</a>.</div>
</main>
<footer><div class="wrap">
<div class="flinks"><a href="../about/">About BonusVault</a><a href="../how-we-rate/">How we rate</a><a href="../affiliate-disclosure/">Affiliate disclosure</a><a href="../privacy-policy/">Privacy policy</a><a href="../contact/">Contact</a><a href="../responsible-gambling/">Responsible gambling</a></div>
<p><b style="color:var(--text)">Affiliate disclosure:</b> BonusVault may earn a commission when you sign up through our links, at no extra cost to you. BonusVault is an independent comparison site and does not offer gambling services. Content is intended only for adults in jurisdictions where online gambling is legal and where the listed operators accept players. Bonus terms are set by each operator and can change at any time.</p>
<p style="margin-top:14px">© 2026 BonusVault</p>
</div></footer>
<div class="toast" id="toast">Code copied</div>
<script>
document.querySelectorAll('.go-copy').forEach(function(a){{a.addEventListener('click',function(){{var c=a.getAttribute('data-code'),n=a.getAttribute('data-name'),t=document.getElementById('toast');try{{navigator.clipboard.writeText(c)}}catch(e){{}}a.textContent='Code copied – continue to '+n;if(t){{t.textContent='Code '+c+' copied';t.classList.add('show');setTimeout(function(){{t.classList.remove('show')}},2200)}}}})}});
document.querySelectorAll('.copy').forEach(function(b){{b.addEventListener('click',function(){{var code=b.getAttribute('data-code');var t=document.getElementById('toast');function done(){{t.textContent='Code '+code.toUpperCase()+' copied';t.classList.add('show');setTimeout(function(){{t.classList.remove('show')}},1600)}}try{{navigator.clipboard.writeText(code).then(done,done)}}catch(e){{done()}}}})}});
</script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "4934c7cfb1ab488e8a4f767b491674e8"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""

def trow(cells, casino=None, head=False):
    tag = "th" if head else "td"
    attr = f' data-casino="{casino}"' if casino else ""
    return f"<tr{attr}>" + "".join(f"<{tag}>{x}</{tag}>" for x in cells) + "</tr>"

OG = {}
CMP_CSS = '<style>.cmp th{width:auto}.cmp td,.cmp th{font-size:14px}</style>'

GUIDES = {}

# 1 Best crypto sportsbooks
rows = trow(["Sportsbook","Best for","Welcome offer","Code"], head=True) + \
  trow(["Stake","Biggest overall sportsbook","200% first deposit","BONUSVAULT"],"stake") + \
  trow(["Shuffle","Big deposit match","200% first deposit","BONUSVAULT"],"shuffle") + \
  trow(["Gamdom","Esports &amp; CS2","15% rakeback, 7 days","DREAMBIG"],"gamdom") + \
  trow(["Roobet","Large live &amp; esports book","No sports welcome bonus","VAULRBONUS"],"roobet")
GUIDES["best-crypto-sportsbooks"] = dict(
 title="Best Crypto Sportsbooks ({{MONTH}}) – Bonus Codes &amp; Welcome Offers",
 desc="Compare the best crypto sportsbooks: Stake, Shuffle, Gamdom and Roobet. Welcome offers, promo codes, KYC and what each one is best for – updated {{MONTH}}.",
 h1="Best <em>crypto sportsbooks</em> in 2026", crumb="Best crypto sportsbooks",
 lead="Want to bet on football, tennis or esports with crypto? These are the crypto sportsbooks we compare, what each one does best, and the codes that unlock their welcome offers. For the bonuses alone, see <a href=\"../sports-betting-bonuses/\">sports betting bonuses</a>.",
 body=CMP_CSS + f"""<h2>Quick comparison</h2><table class="cmp">{rows}</table>
<h2>Stake – best overall crypto sportsbook</h2>
<p>Stake combines one of the largest crypto sportsbooks with a full casino in a single account. Markets cover major football leagues, tennis, basketball, esports and much more, and you can deposit with a long list of cryptocurrencies. New players can claim a 200% first deposit bonus with code BONUSVAULT (40x wagering applies).</p>
{box("stake")}
<h2>Shuffle – best for a large deposit match</h2>
<p>Shuffle is a crypto-first sportsbook and casino with fast crypto payments. Its welcome offer is a 200% match on your first deposit, with a $100 minimum deposit and KYC level 1 required before the bonus is applied. Wagering is 40x on deposit plus bonus.</p>
{box("shuffle")}
<h2>Gamdom – best for esports and CS2 betting</h2>
<p>Gamdom has been around since 2016 and is especially popular for esports, with a strong CS2 selection next to regular sports. Instead of a deposit match, new players get 15% instant rakeback for 7 days – with no wagering on the rakeback.</p>
{box("gamdom")}
<h2>Roobet – big sportsbook, casino-focused welcome offer</h2>
<p>Roobet has a large sportsbook with live betting and esports. It doesn't have a dedicated sports welcome bonus – its 20% cashback for new players is aimed at casino play – and sports promos are mostly bet insurance and odds boosts. See <a href="../sports-betting-bonuses/">sports betting bonuses</a> for a full comparison.</p>
<h2>How to choose a crypto sportsbook</h2>
<ul class="list">
<li><b>Welcome offer type:</b> a deposit match gives more bonus money up front but comes with wagering. Rakeback and cashback give less up front but are usually withdrawable straight away.</li>
<li><b>Markets:</b> if you mainly bet on esports, look for a site with a strong esports section. For mainstream sports, a bigger sportsbook usually means more markets.</li>
<li><b>KYC:</b> check when verification is required – some sites ask before the bonus, others only before withdrawals.</li>
<li><b>Availability:</b> every sportsbook blocks some countries. Check the restricted list in the terms before you sign up.</li>
</ul>""",
 faq=[("What is the best crypto sportsbook?","It depends on what you want. Stake is the biggest all-round option, Shuffle has a large deposit match, Gamdom is strong for esports, and Roobet has a large live and esports book."),
      ("Can I use a casino welcome bonus for sports betting?","Some sites let you choose a sports or casino version of the welcome offer. Always check the bonus terms for which bets count towards wagering."),
      ("Do crypto sportsbooks require KYC?","Most can request verification. Some require it before the bonus is credited, others typically before larger withdrawals."),
      ("Which crypto sportsbook has no wagering?","Gamdom's 15% welcome rakeback works on sports bets and comes without wagering requirements.")])

# 2 No wagering bonuses
GUIDES["no-wagering-casino-bonuses"] = dict(
 title="No Wagering Casino Bonuses (2026) – Rakeback &amp; Cashback Offers",
 desc="Crypto casino bonuses with no wagering requirements: Gamdom 15% rakeback and Roobet 20% cashback. How no-wagering offers work vs deposit bonuses – {{MONTH}}.",
 h1="No wagering <em>casino bonuses</em>", crumb="No wagering bonuses",
 lead="Most deposit bonuses must be wagered many times before you can withdraw. No-wagering offers skip that – what you get back is yours to keep. Here are the no-wagering welcome offers we track and how they compare with classic deposit bonuses.",
 body=f"""<h2>What does "no wagering" mean?</h2>
<p>A wagering requirement is how many times you must bet a bonus before it can be withdrawn. With 40x wagering on a $100 bonus, you need to place $4,000 in bets first. A no-wagering bonus has no such requirement: cashback or rakeback lands in your balance as real money.</p>
<h2>Gamdom – 15% instant rakeback for 7 days</h2>
<p>New Gamdom players get 15% of the house edge back on every bet, credited instantly for the first 7 days. There's no wagering on the rakeback, so it can be withdrawn directly. Activate the offer soon after signing up.</p>
{box("gamdom")}
<h2>Roobet – 20% cashback for 7 days</h2>
<p>Roobet gives new players 20% cashback during their first week, up to $200 per day and $1,400 in total. The cashback comes without wagering, and the minimum deposit is just $5.</p>
{box("roobet")}
<h2>No wagering vs deposit match: which is better?</h2>
<p>A deposit match like the 200% offers at <span data-casino="stake"><a href="../stake/">Stake</a></span><span data-needs="stake,shuffle"> and </span><span data-casino="shuffle"><a href="../shuffle/">Shuffle</a></span> gives you much more bonus money up front, but you'll need to meet 40x wagering before withdrawing. No-wagering rakeback and cashback give less up front, but every dollar you get back is yours immediately.</p>
<ul class="list"><li><b>Choose a deposit match</b> if you plan to play a lot anyway and want the biggest starting balance.</li><li><b>Choose no-wagering</b> if you want simple terms and the ability to withdraw at any time.</li></ul>""",
 faq=[("Are no wagering bonuses really withdrawable?","Yes. Rakeback and cashback with no wagering are credited as real balance that can be withdrawn, subject to the casino's normal withdrawal rules."),
      ("Which crypto casinos offer no wagering bonuses?","Gamdom offers 15% instant rakeback for 7 days and Roobet offers 20% cashback for 7 days, both without wagering."),
      ("Is rakeback the same as cashback?","Not exactly. Rakeback returns part of the house edge on every bet, win or lose. Cashback returns a percentage of your net losses over a period."),
      ("Why do deposit bonuses have wagering?","Wagering stops players from depositing, taking the bonus and withdrawing immediately. In return, deposit bonuses are usually larger.")])

# 3 Stake vs Roobet
rows = trow(["","Stake","Roobet"], head=True) + \
 trow(["Welcome offer","200% first deposit bonus","20% cashback for 7 days"]) + \
 trow(["Wagering","40x on deposit + bonus","None on cashback"]) + \
 trow(["Minimum deposit","$10","$5"]) + \
 trow(["Code","BONUSVAULT","VAULRBONUS"]) + \
 trow(["Licence","Curaçao","Curaçao"]) + \
 trow(["Sportsbook","Yes","Yes"]) + \
 trow(["KYC","Level-based","On request"])
GUIDES["stake-vs-roobet"] = dict(
 title="Stake vs Roobet ({{MONTH}}) – Bonus, Games &amp; Rakeback Compared",
 desc="Stake vs Roobet: 200% deposit bonus vs 20% no-wagering cashback, number of games, rakeback, VIP and sportsbook. Side-by-side table plus codes BONUSVAULT and VAULRBONUS.",
 h1="Stake vs <em>Roobet</em>", crumb="Stake vs Roobet",
 lead="Stake and Roobet are two of the best-known crypto casinos, but their welcome offers work very differently. Here's a side-by-side comparison to help you pick.",
 body=CMP_CSS + f"""<h2>Side-by-side</h2><table class="cmp">{rows}</table>
<h2>Welcome offer</h2>
<p>Stake gives a 200% match on your first deposit – a much bigger starting balance – but 40x wagering applies to your deposit plus the bonus. Roobet instead returns 20% of your losses as cashback during your first 7 days, with no wagering, capped at $200 per day and $1,400 in total.</p>
<h2>Number of games</h2>
<p>Roobet has the bigger game library. Independent reviews in 2026 list Roobet at 5,000+ games and Stake at around 3,000–3,500. Stake makes up for it with a larger range of in-house Originals such as Crash, Mines, Plinko, Dice and Limbo. If slot variety matters most, Roobet has the edge; if you mostly play Originals or bet on sports, Stake does.</p>
<h2>Rakeback and VIP</h2>
<p>Signing up at Stake with a welcome code activates rakeback from day one, and Stake's VIP program adds weekly and monthly bonuses from Bronze ($10,000 wagered). Roobet rewards regular play through RooWards. For high-volume players Stake's VIP ladder is the deeper of the two – see our <a href="../best-crypto-casino-high-rollers/">high roller comparison</a> and <a href="../stake-weekly-bonus-calculator/">Stake weekly bonus calculator</a>.</p>
<h2>Sportsbook and casino</h2>
<p>Both sites combine a casino and a sportsbook in one account. Stake is known for one of the biggest sportsbooks in crypto, while Roobet adds regular raffles and its RooWards rewards program.</p>
<h2>Verdict</h2>
<p><b>Pick Stake</b> if you want the largest bonus up front and a huge sportsbook. <b>Pick Roobet</b> if you prefer simple, no-wagering cashback and a low $5 minimum deposit.</p>
{box("stake")}{box("roobet")}""",
 faq=[("Is Stake or Roobet better?","Stake offers a bigger deposit bonus and a very large sportsbook. Roobet offers no-wagering cashback and a lower minimum deposit. The better choice depends on how you play."),
      ("Which has the better welcome bonus, Stake or Roobet?","Stake's 200% match is larger but has 40x wagering on deposit plus bonus. Roobet's 20% cashback is smaller but has no wagering."),
      ("Does Roobet have more games than Stake?","Yes. Reviews in 2026 list Roobet at 5,000+ games and Stake at around 3,000–3,500, while Stake has more in-house Originals."),
      ("Can I use both Stake and Roobet?","Yes, if both are available in your country you can open an account at each and claim both welcome offers.")])

# 4 Stake vs Shuffle
rows = trow(["","Stake","Shuffle"], head=True) + \
 trow(["Welcome offer","200% first deposit bonus","200% first deposit match"]) + \
 trow(["Minimum deposit","$10","$100"]) + \
 trow(["Wagering","40x on deposit + bonus","40x on deposit + bonus"]) + \
 trow(["Max bet while wagering","1% of deposit","See Shuffle terms"]) + \
 trow(["KYC before bonus","Yes, level 2","Yes, level 1"]) + \
 trow(["How the bonus is added","Live support after deposit","Live support after deposit, before first bet"]) + \
 trow(["Code","BONUSVAULT","BONUSVAULT"]) + \
 trow(["Licence","Curaçao","Curaçao"]) + \
 trow(["Sportsbook","Yes","Yes"])
GUIDES["stake-vs-shuffle"] = dict(
 title="Stake vs Shuffle ({{MONTH}}) – Bonus, Wagering &amp; KYC Compared",
 desc="Stake vs Shuffle: both offer a 200% welcome bonus, but minimum deposit, wagering and KYC differ. Full comparison and codes – updated {{MONTH}}.",
 h1="Stake vs <em>Shuffle</em>", crumb="Stake vs Shuffle",
 lead="Stake and Shuffle both advertise a 200% welcome bonus, so the details decide which one is better for you. Here's how they compare.",
 body=CMP_CSS + f"""<h2>Side-by-side</h2><table class="cmp">{rows}</table>
<h2>Welcome offer details</h2>
<p>Both sites match your first deposit by 200% and both apply 40x wagering to the deposit plus the bonus – so a $100 deposit means $12,000 in qualifying bets at either. The real differences are the minimum deposit ($10 at Stake, $100 at Shuffle) and verification: Stake asks for KYC level 2 before adding the bonus, Shuffle level 1. At both, the bonus is added by live support after your deposit – at Shuffle you must ask before your first bet. Stake also caps each qualifying bet at 1% of your deposit.</p>
<h2>Verdict</h2>
<p><b>Pick Stake</b> for a lower minimum deposit and a quicker start. <b>Pick Shuffle</b> if you plan to deposit $100 or more anyway and prefer lighter verification (level 1).</p>
{box("stake")}{box("shuffle")}""",
 faq=[("Do Stake and Shuffle have the same bonus?","Both offer a 200% first deposit match with 40x wagering on deposit plus bonus. Stake starts at $10 and needs KYC level 2; Shuffle starts at $100 and needs KYC level 1."),
      ("Which is better for small deposits, Stake or Shuffle?","Stake, because its welcome offer starts from a $10 deposit compared with $100 at Shuffle."),
      ("Can I use the same code at Stake and Shuffle?","Yes, our code BONUSVAULT works at both.")])

# 5 Rakeback explained
GUIDES["rakeback-explained"] = dict(
 title="What Is Rakeback? Crypto Casino Rakeback Explained + Best Offers ({{MONTH}})",
 desc="What is rakeback at crypto casinos, how is it calculated and how is it different from cashback? Examples, a free rakeback calculator and the best rakeback offers, including 15% with no wagering.",
 h1="What is <em>rakeback</em>?", crumb="Rakeback explained",
 lead="Rakeback is one of the most common rewards at crypto casinos. Here's what it is, how it's calculated and how it compares with cashback and deposit bonuses.",
 body=f"""<h2>Rakeback in one sentence</h2>
<p>Rakeback gives you back a percentage of the casino's edge on every bet you place – whether you win or lose.</p>
<h2>How rakeback is calculated</h2>
<p>Every casino game has a house edge. If a game has a 1% edge and you wager $1,000, the casino's expected profit is about $10. With 15% rakeback, you would get roughly 15% of that, around $1.50, back. The more you wager, the more rakeback you collect.</p>
<h2>Rakeback vs cashback</h2>
<p><b>Rakeback</b> is based on how much you bet, regardless of results. <b>Cashback</b> is based on your net losses over a period – if you finish in profit, there's usually nothing to pay back. Both are often paid out without wagering requirements.</p>
<h2>Rakeback vs deposit bonus</h2>
<p>A deposit bonus gives you a bigger balance up front but usually has wagering requirements. Rakeback is smaller per bet but often withdrawable straight away, which makes it easier to understand and use.</p>
<h2>Best rakeback welcome offer</h2>
<p>Gamdom gives new players 15% instant rakeback for their first 7 days, with no wagering on the rakeback.</p>
{box("gamdom")}
<p data-casino="roobet">Prefer cashback? Roobet offers 20% cashback for your first 7 days – see our <a href="../no-wagering-casino-bonuses/">no wagering bonuses</a> guide.</p>""",
 faq=[("Is rakeback worth it?","Rakeback reduces the cost of playing over time. It won't turn a losing session into a win, but it gives back part of the house edge on every bet."),
      ("Is rakeback paid even if I win?","Yes. Rakeback is based on how much you wager, not on whether you win or lose."),
      ("Does rakeback have wagering requirements?","Often not. Gamdom's welcome rakeback, for example, has no wagering.")])

# 6 KYC guide
GUIDES["crypto-casino-kyc"] = dict(
 title="Crypto Casino KYC Explained (2026) – When Do You Need to Verify?",
 desc="When do crypto casinos ask for KYC verification? What documents are needed and how Stake, Shuffle, Gamdom and Roobet handle KYC – updated {{MONTH}}.",
 h1="Crypto casino <em>KYC</em> explained", crumb="Crypto casino KYC",
 lead="KYC (Know Your Customer) is identity verification. Even crypto casinos can ask for it. Here's when it usually happens, what you may need, and how the casinos we compare handle it.",
 body=CMP_CSS + f"""<h2>What is KYC?</h2>
<p>KYC means proving who you are, usually with an ID document and sometimes proof of address. Licensed casinos use it to prevent fraud, underage gambling and money laundering, and to check that players aren't in restricted countries.</p>
<h2>When do crypto casinos ask for KYC?</h2>
<ul class="list"><li><b>Before a bonus</b> – some casinos verify you before crediting a welcome offer.</li><li><b>Before withdrawals</b> – especially larger ones.</li><li><b>On request</b> – if account activity needs to be checked.</li></ul>
<h2>KYC at the casinos we compare</h2>
<table class="cmp">{trow(["Casino","KYC approach"],head=True)}{trow(["Stake","Level-based – higher levels for larger withdrawals"],"stake")}{trow(["Shuffle","KYC level 1 required before the welcome bonus"],"shuffle")}{trow(["Gamdom","On request, e.g. before withdrawals"],"gamdom")}{trow(["Roobet","On request, e.g. before withdrawals or promotions"],"roobet")}</table>
<h2>What you might need</h2>
<ul class="list"><li>A valid ID (passport, ID card or driving licence)</li><li>Proof of address (e.g. a recent utility bill or bank statement)</li><li>Sometimes proof that you own the wallet or payment method</li></ul>
<div class="note"><b>Important:</b> casinos check your country during KYC. Accounts opened from restricted countries – including via VPN – can be closed and winnings withheld. Only sign up where the casino accepts players.</div>""",
 faq=[("Do all crypto casinos require KYC?","Most can require it at some point, even if you can start playing with basic details. Rules differ per casino."),
      ("What documents are needed for casino KYC?","Usually an ID document and sometimes proof of address or proof of wallet ownership."),
      ("Can I avoid KYC by using a VPN?","No. Using a VPN to get around restrictions breaks casino rules and can lead to closed accounts and lost winnings.")])

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"new_guides.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"stake_pages.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"highroller_page.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"claim_pages.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"batch2_pages.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"trust_pages.py")).read())

GUIDE_TITLES = {
 "best-crypto-sportsbooks":"Best crypto sportsbooks",
 "no-wagering-casino-bonuses":"No wagering bonuses",
 "stake-vs-roobet":"Stake vs Roobet",
 "stake-vs-shuffle":"Stake vs Shuffle",
 "rakeback-explained":"What is rakeback?",
 "crypto-casino-kyc":"Crypto casino KYC",
}
GUIDE_NEEDS = {"stake-vs-roobet":"stake,roobet","stake-vs-shuffle":"stake,shuffle","no-wagering-casino-bonuses":"gamdom,roobet","rakeback-explained":"gamdom"}
GUIDE_TITLES.update(EXTRA_TITLES)
GUIDE_NEEDS.update(EXTRA_NEEDS)

for slug, g in GUIDES.items():
    links = "".join(
        f'<a{(" data-needs=%s" % chr(34)+GUIDE_NEEDS[s]+chr(34)) if s in GUIDE_NEEDS else ""} href="../{s}/"><b>{t}</b><span>Read guide</span></a>'
        for s, t in GUIDE_TITLES.items() if s != slug)
    h = page(slug, g["title"], g["desc"], g["h1"], g["lead"], g["body"], g["faq"], g["crumb"]).replace("{GUIDE_LINKS_PLACEHOLDER}", links)
    d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(h)

json.dump({"titles":GUIDE_TITLES,"needs":GUIDE_NEEDS,"trust":TRUST_SLUGS}, open(os.path.join(os.path.dirname(__file__),"guides.json"),"w"))
print("ok", len(GUIDES))
