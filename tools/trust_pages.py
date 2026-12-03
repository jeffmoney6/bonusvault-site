# Trust / E-E-A-T pages. Executed inside build_guides.py (has GUIDES, trow, CMP_CSS, box).
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from scores import CRITERIA, SCORES, NOTES, total, ORDER

_NAMES = {"stake": "Stake", "shuffle": "Shuffle", "gamdom": "Gamdom", "roobet": "Roobet"}
_crit_rows = trow(["Criterion", "Weight", "What we look at"], head=True) + "".join(trow([label, f"{w}%", desc]) for k, label, w, desc in CRITERIA)
_score_rows = trow(["Casino"] + [label for _, label, _, _ in CRITERIA] + ["Score"], head=True) + "".join(
    trow([f'<a href="../{s}/">{_NAMES[s]}</a>'] + [str(SCORES[s][k]) for k, _, _, _ in CRITERIA] + [f"<b>{total(s)}</b>"], casino=s) for s in ORDER)

GUIDES["how-we-rate"] = dict(
 title="How We Rate Crypto Casinos – BonusVault Scoring Method",
 desc="How BonusVault scores crypto casinos: the five criteria, their weights and the current scores for Stake, Gamdom, Roobet and Shuffle.",
 h1="How we <em>rate</em> casinos", crumb="How we rate",
 lead="Every casino on BonusVault gets a score out of 10 based on the same five criteria. Here's exactly how it works, so you can judge the rankings yourself.",
 body=CMP_CSS + f"""<h2>The five criteria</h2>
<table class="cmp">{_crit_rows}</table>
<p>Each criterion is scored from 1 to 10. The final score is the weighted average of the five.</p>
<h2>Current scores</h2>
<table class="cmp">{_score_rows}</table>
<h2>What the score is based on</h2>
<p>Scores are based on each casino's published terms and offers – welcome bonus, wagering rules, minimum deposit, products, verification rules and licence details. We check these against the casino's own pages and update the scores when terms change.</p>
<div class="note"><b>What the score is not:</b> we don't currently run test deposits and withdrawals at every casino, so payout speed and customer support aren't part of the score. Always read the casino's own terms before you sign up.</div>
<h2>Commission and rankings</h2>
<p>BonusVault earns a commission when you sign up through our links. Rankings are ordered by the score above, using the same method for every casino.</p>""",
 faq=[("How are BonusVault scores calculated?","Each casino is scored 1–10 on bonus value, bonus terms, product range, verification friction and licence transparency. The final score is the weighted average."),
      ("How often are scores updated?","We update scores when a casino changes its welcome offer or terms."),
      ("Do casinos pay for a higher ranking?","Rankings follow the published scoring method. We earn commission from sign-ups, which is disclosed on every page.")])

GUIDES["about"] = dict(
 title="About BonusVault – Independent Crypto Casino Bonus Comparison",
 desc="About BonusVault: an independent comparison site for crypto casino and sportsbook bonuses. How we work, how we make money and how we rate casinos.",
 h1="About <em>BonusVault</em>", crumb="About",
 lead="BonusVault compares crypto casino and sportsbook welcome offers in one place, so you can see the real terms behind each bonus before you sign up.",
 body="""<h2>What we do</h2>
<p>We collect the welcome offers, wagering rules, verification requirements and licence details of crypto casinos and present them side by side. Our guides explain how bonuses, rakeback, cashback and wagering actually work, and our calculators let you check the numbers yourself.</p>
<h2>How we make money</h2>
<p>BonusVault is free to use. When you sign up at a casino through our links or codes, we may earn a commission from the casino. This doesn't cost you anything and doesn't change the offer you get.</p>
<h2>How we rate casinos</h2>
<p>Every casino is scored with the same published method. See <a href="../how-we-rate/">how we rate</a> for the criteria, weights and current scores.</p>
<h2>Who we're for</h2>
<p>BonusVault is for adults in countries where online gambling is legal and where the casinos we list accept players. Casinos that don't accept players from your country are hidden automatically.</p>
<h2>Gamble responsibly</h2>
<p>Gambling should be entertainment, not a way to make money. Read our <a href="../responsible-gambling/">responsible gambling</a> page for tools and support.</p>""",
 faq=[("Is BonusVault a casino?","No. BonusVault is a comparison site. We don't offer gambling services and don't hold any player funds."),
      ("Is BonusVault free to use?","Yes. We earn commission from casinos when you sign up through our links, at no cost to you."),
      ("Why can't I see some casinos?","Casinos that don't accept players from your country are hidden automatically.")])

GUIDES["responsible-gambling"] = dict(
 title="Responsible Gambling – Tools, Warning Signs &amp; Where to Get Help",
 desc="Responsible gambling guide: setting limits, warning signs of problem gambling, self-exclusion tools at crypto casinos and free organisations that can help.",
 h1="Responsible <em>gambling</em>", crumb="Responsible gambling",
 lead="Gambling should always be entertainment. Here's how to stay in control, the signs that it may be becoming a problem, and where to get free, confidential help.",
 body="""<h2>Keep it fun: simple rules</h2>
<ul class="list"><li>Only gamble with money you can afford to lose.</li><li>Set a budget and a time limit before you start.</li><li>Never chase losses.</li><li>Don't gamble when you're stressed, upset or have been drinking.</li><li>Treat bonuses as entertainment value, not a way to make money.</li></ul>
<h2>Tools at most crypto casinos</h2>
<ul class="list"><li><b>Deposit limits</b> – daily, weekly or monthly caps.</li><li><b>Loss and wager limits</b> on some sites.</li><li><b>Cool-off periods</b> – lock your account for a set time.</li><li><b>Self-exclusion</b> – close your account for months or permanently.</li></ul>
<p>You'll usually find these under account settings or "responsible gambling". If you can't find them, contact the casino's support.</p>
<h2>Warning signs</h2>
<ul class="list"><li>Spending more money or time than you planned.</li><li>Borrowing money or selling things to gamble.</li><li>Hiding gambling from people close to you.</li><li>Feeling anxious or irritable when not gambling.</li><li>Gambling to win back losses or escape problems.</li></ul>
<h2>Where to get help</h2>
<ul class="list"><li><a href="https://www.begambleaware.org" target="_blank" rel="noopener">BeGambleAware.org</a> – free advice and support.</li><li><a href="https://www.gamblersanonymous.org" target="_blank" rel="noopener">Gamblers Anonymous</a> – peer support groups worldwide.</li><li><a href="https://www.gamblingtherapy.org" target="_blank" rel="noopener">Gambling Therapy</a> – free online support in many languages.</li></ul>
<div class="note"><b>Blocking software:</b> tools such as Gamban or BetBlocker can block gambling sites on your devices.</div>""",
 faq=[("How do I set a deposit limit?","Most casinos offer deposit limits in account settings. Set them before you start playing."),
      ("What is self-exclusion?","Self-exclusion closes your casino account for a chosen period or permanently, so you can't gamble there."),
      ("Where can I get help with gambling problems?","Free, confidential support is available from organisations such as BeGambleAware, Gamblers Anonymous and Gambling Therapy.")])


_EMAIL = "contact@bonusvaultcodes.com"

GUIDES["affiliate-disclosure"] = dict(
 title="Affiliate Disclosure – How BonusVault Makes Money",
 desc="BonusVault affiliate disclosure: which casinos we earn commission from, how it works, and why it doesn't change the offer you get or our rankings.",
 h1="Affiliate <em>disclosure</em>", crumb="Affiliate disclosure",
 lead="BonusVault is free to use because casinos pay us when players sign up through our links and codes. Here's exactly how that works.",
 body=CMP_CSS + """<h2>How we earn money</h2>
<p>We're part of the affiliate programs of the casinos we list. When you sign up through one of our links or use one of our codes, the casino may pay us a commission – usually a share of the revenue it makes from players we refer.</p>
<table class="cmp">""" + trow(["Casino","Our code"],head=True) + trow(["Stake","BONUSVAULT"]) + trow(["Shuffle","BONUSVAULT"]) + trow(["Gamdom","DREAMBIG"]) + trow(["Roobet","VAULRBONUS"]) + """</table>
<h2>What this means for you</h2>
<ul class="list"><li><b>It costs you nothing.</b> You get the same offer – or a better one – as signing up directly.</li><li><b>It doesn't buy rankings.</b> Every casino is scored with the same <a href="../how-we-rate/">published method</a>.</li><li><b>Links are marked.</b> Casino links on BonusVault carry rel="sponsored", the label search engines use for paid links.</li></ul>
<h2>What we don't do</h2>
<p>We don't accept payment for higher scores, we don't publish made-up reviews, and we don't promote using a VPN to get around country restrictions.</p>""",
 faq=[("Does BonusVault get paid by casinos?","Yes. We earn commission from casinos when players sign up through our links or codes."),
      ("Does using a BonusVault code cost me anything?","No. The offer is the same or better than signing up without a code.")])

GUIDES["privacy-policy"] = dict(
 title="Privacy Policy – BonusVault",
 desc="BonusVault privacy policy: what data is processed when you visit, cookieless analytics, country detection, third-party fonts and casino links.",
 h1="Privacy <em>policy</em>", crumb="Privacy policy",
 lead="Short version: BonusVault has no accounts, no sign-up forms and sets no cookies of its own. Here's everything that happens with data when you visit.",
 body="""<h2>Who is responsible</h2>
<p>BonusVault (bonusvaultcodes.com). Questions about privacy: <a href="mailto:""" + _EMAIL + """">""" + _EMAIL + """</a>.</p>
<h2>What we process and why</h2>
<ul class="list">
<li><b>Country detection:</b> our hosting provider Cloudflare reads your IP address to work out which country you're in, so we only show casinos that accept players there. We don't store your IP address.</li>
<li><b>Analytics:</b> we use Cloudflare Web Analytics, which doesn't use cookies and doesn't track you across sites. It gives us totals such as page views, referring sites, countries and device types.</li>
<li><b>Fonts:</b> our fonts load from Google Fonts, so your browser connects to Google's servers, which see your IP address. See <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google's privacy policy</a>.</li>
<li><b>Casino link clicks:</b> casino buttons go through a short link on our site (for example /go/stake). We count how many times each casino link is clicked per day – only the casino name, the date and a number. We don't store your IP address, use cookies or create any profile.</li>
<li><b>Email:</b> if you email us, we use your message and address only to reply.</li>
</ul>
<h2>Cookies</h2>
<p>BonusVault itself sets no cookies. When you click a casino link, you leave our site and the casino's own privacy policy and cookies apply – including the referral tracking that tells the casino you came from us.</p>
<h2>Your rights</h2>
<p>Depending on where you live, you may have the right to access, correct or delete personal data about you. Since we don't keep visitor profiles, there's usually nothing stored – but email us and we'll check.</p>
<h2>Changes</h2>
<p>We'll update this page if anything changes. The date at the top shows the latest version.</p>""",
 faq=[("Does BonusVault track which casino I click?","We count clicks per casino per day as a single number. No IP address, cookies or personal data are stored."),
      ("Does BonusVault use cookies?","No, BonusVault sets no cookies of its own. Casinos you visit through our links use their own cookies."),
      ("Does BonusVault store my IP address?","No. Cloudflare uses it to detect your country when the page loads, but we don't store it.")])

GUIDES["contact"] = dict(
 title="Contact BonusVault",
 desc="Contact BonusVault: report outdated bonus terms, a code that doesn't work or a mistake on the site.",
 h1="Contact <em>BonusVault</em>", crumb="Contact",
 lead="Found a code that doesn't work, terms that have changed or a mistake on the site? Let us know – corrections are the most useful emails we get.",
 body="""<h2>Email</h2>
<p><a class="btn" style="display:inline-block" href="mailto:""" + _EMAIL + """">""" + _EMAIL + """</a></p>
<h2>What we can help with</h2>
<ul class="list"><li>Outdated bonus terms or codes</li><li>Errors on a page</li><li>Questions about how we rate casinos</li><li>Privacy questions</li></ul>
<h2>What we can't help with</h2>
<p>We're a comparison site, not a casino. For deposits, withdrawals, verification or a closed account, contact the casino's own support – only they can see your account.</p>
<div class="note"><b>Worried about your gambling?</b> See our <a href="../responsible-gambling/">responsible gambling</a> page for free, confidential help.</div>""",
 faq=[("Can BonusVault help with my casino account?","No. Only the casino's own support can help with deposits, withdrawals or verification."),
      ("How do I report a code that doesn't work?","Email us at " + _EMAIL + " with the casino name and what happened.")])

TRUST_SLUGS = ["how-we-rate", "about", "responsible-gambling", "affiliate-disclosure", "privacy-policy", "contact"]
