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

TRUST_SLUGS = ["how-we-rate", "about", "responsible-gambling"]
