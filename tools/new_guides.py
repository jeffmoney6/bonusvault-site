# Extra long-tail pages. Executed inside build_guides.py (has GUIDES, box, trow, CMP_CSS).

CALC_CSS = """<style>
.calc{background:var(--white);border:2px solid var(--ink);border-radius:8px;padding:24px;margin:24px 0}
.calc .row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.calc label{display:block;font-size:14px;color:var(--ink);font-weight:600;margin-bottom:6px}
.calc input,.calc select{width:100%;background:var(--paper);border:2px solid var(--ink);border-radius:6px;color:var(--ink);padding:12px;font-size:16px;font-family:inherit}
.calc input:focus,.calc select:focus{outline:3px solid var(--stamp);outline-offset:1px}
.res{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:18px}
.res div{background:var(--ticket);border:2px solid var(--ink);border-radius:6px;padding:14px}
.res span{display:block;font-size:13px;color:#3B3510;font-weight:600}
.res b{display:block;font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:36px;line-height:1;color:var(--ink);margin-top:4px}
@media(max-width:760px){.calc .row,.res{grid-template-columns:1fr}}
</style>"""

WAGER_CALC = CALC_CSS + """
<div class="calc">
  <div class="row">
    <div><label for="wb">Bonus amount ($)</label><input id="wb" type="number" min="0" value="100"></div>
    <div><label for="wd">Deposit amount ($)</label><input id="wd" type="number" min="0" value="50"></div>
    <div><label for="wx">Wagering requirement (x)</label><input id="wx" type="number" min="0" value="40"></div>
    <div><label for="wt">Wagering applies to</label><select id="wt"><option value="b">Bonus only</option><option value="db">Deposit + bonus</option></select></div>
    <div><label for="we">House edge of games you play (%)</label><input id="we" type="number" min="0" step="0.1" value="3"></div>
    <div><label for="wa">Average bet size ($)</label><input id="wa" type="number" min="0" step="0.1" value="1"></div>
  </div>
  <div class="res">
    <div><span>Total to wager</span><b id="r1">$4,000</b></div>
    <div><span>Expected cost</span><b id="r2">$120</b></div>
    <div><span>Bets needed</span><b id="r3">4,000</b></div>
  </div>
  <p class="terms" style="margin-top:12px">Expected cost = total wagered × house edge. It's an average – real results vary a lot in both directions.</p>
</div>
<script>
(function(){
  var f=function(n){return n.toLocaleString('en-US',{maximumFractionDigits:0})};
  function calc(){
    var b=+document.getElementById('wb').value||0, d=+document.getElementById('wd').value||0,
        x=+document.getElementById('wx').value||0, t=document.getElementById('wt').value,
        e=(+document.getElementById('we').value||0)/100, a=+document.getElementById('wa').value||0;
    var total=(t==='db'?(b+d):b)*x;
    document.getElementById('r1').textContent='$'+f(total);
    document.getElementById('r2').textContent='$'+f(total*e);
    document.getElementById('r3').textContent=a>0?f(Math.ceil(total/a)):'–';
  }
  ['wb','wd','wx','wt','we','wa'].forEach(function(id){var el=document.getElementById(id);el.addEventListener('input',calc);el.addEventListener('change',calc)});
  calc();
})();
</script>"""

RAKE_CALC = CALC_CSS + """
<div class="calc">
  <div class="row">
    <div><label for="ra">Total amount wagered ($)</label><input id="ra" type="number" min="0" value="1000"></div>
    <div><label for="re">House edge (%)</label><input id="re" type="number" min="0" step="0.1" value="1"></div>
    <div><label for="rp">Rakeback (%)</label><input id="rp" type="number" min="0" step="0.5" value="15"></div>
  </div>
  <div class="res">
    <div><span>Expected house edge</span><b id="q1">$10</b></div>
    <div><span>Your rakeback</span><b id="q2">$1.50</b></div>
    <div><span>Net expected cost</span><b id="q3">$8.50</b></div>
  </div>
  <p class="terms" style="margin-top:12px">Rakeback = amount wagered × house edge × rakeback %. Casinos may calculate it slightly differently – check their terms.</p>
</div>
<script>
(function(){
  var f=function(n){return n.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})};
  function calc(){
    var a=+document.getElementById('ra').value||0, e=(+document.getElementById('re').value||0)/100, p=(+document.getElementById('rp').value||0)/100;
    var edge=a*e, rb=edge*p;
    document.getElementById('q1').textContent='$'+f(edge);
    document.getElementById('q2').textContent='$'+f(rb);
    document.getElementById('q3').textContent='$'+f(edge-rb);
  }
  ['ra','re','rp'].forEach(function(id){document.getElementById(id).addEventListener('input',calc)});
  calc();
})();
</script>"""

GUIDES["wagering-calculator"] = dict(
 title="Wagering Requirement Calculator – How Much Do You Need to Bet?",
 desc="Free casino wagering requirement calculator. Enter your bonus, deposit and wagering (e.g. 40x) to see how much you need to bet and the expected cost.",
 h1="Wagering requirement <em>calculator</em>", crumb="Wagering calculator",
 lead="Enter your bonus details to see exactly how much you need to wager before a casino bonus can be withdrawn – and roughly what it's likely to cost you on average.",
 body=WAGER_CALC + """
<h2>How wagering requirements work</h2>
<p>A wagering requirement (also called playthrough or rollover) is the number of times you must bet a bonus before you can withdraw it. A $100 bonus with 40x wagering means $4,000 in total bets.</p>
<p>Some casinos apply the requirement to the bonus only. Others apply it to the deposit <b>plus</b> the bonus, which doubles or triples the amount you need to wager. Always check which one applies.</p>
<h3>Example</h3>
<p>You deposit $50 and get a 200% bonus of $100 with 40x wagering on the bonus only: 100 × 40 = <b>$4,000</b> to wager. If the requirement were on deposit + bonus: (50 + 100) × 40 = <b>$6,000</b>.</p>
<h2>Why the expected cost matters</h2>
<p>Every game has a house edge. On average, the casino keeps that percentage of everything you bet. Wagering $4,000 on games with a 3% edge has an expected cost of about $120 – more than the $100 bonus. On lower-edge games, the same wagering costs less. That's why the games you play (and which games count towards wagering) matter as much as the bonus size.</p>
<h2>Bonuses without wagering</h2>
<p>Rakeback and cashback offers usually come without wagering. See our guide to <a href="../no-wagering-casino-bonuses/">no wagering casino bonuses</a>, or work out rakeback with our <a href="../rakeback-calculator/">rakeback calculator</a>.</p>""",
 faq=[("How do I calculate a wagering requirement?","Multiply the bonus amount by the wagering multiplier. If wagering applies to deposit and bonus, add them together first, then multiply."),
      ("What does 40x wagering mean?","You must bet 40 times the bonus amount (or deposit + bonus, depending on the terms) before you can withdraw it."),
      ("Do all games count towards wagering?","Not always. Many casinos count slots at 100% but table games, live casino or sports at a lower rate, or exclude some games entirely. Check the bonus terms."),
      ("Is a bonus with wagering worth it?","It can be if you plan to play anyway, but the expected cost of the wagering can exceed the bonus value on high-edge games.")])

GUIDES["rakeback-calculator"] = dict(
 title="Rakeback Calculator – How Much Rakeback Will You Get?",
 desc="Free crypto casino rakeback calculator. Enter how much you wager, the house edge and your rakeback % to see what you get back and your net cost.",
 h1="Rakeback <em>calculator</em>", crumb="Rakeback calculator",
 lead="See how much rakeback you'll actually earn based on how much you wager, the house edge of your games and your rakeback percentage.",
 body=RAKE_CALC + """
<h2>How rakeback is calculated</h2>
<p>Rakeback returns a share of the casino's expected profit – the house edge – on every bet. The formula is simple: <b>amount wagered × house edge × rakeback %</b>. Wager $1,000 on a game with a 1% edge at 15% rakeback and you get back about $1.50.</p>
<p>Because rakeback depends on the house edge, games with a higher edge generate more rakeback per bet – but also cost more on average. Rakeback reduces your cost; it doesn't turn a negative expected value positive.</p>
<h2>Rakeback offers</h2>
<p>New Gamdom players get 15% instant rakeback for their first 7 days, with no wagering. Read more in <a href="../rakeback-explained/">what is rakeback?</a></p>
""" + box("gamdom"),
 faq=[("How is casino rakeback calculated?","Rakeback is usually the amount wagered multiplied by the game's house edge, multiplied by your rakeback percentage."),
      ("Is 15% rakeback good?","15% is a generous rate for a welcome offer, especially without wagering. The actual amount depends on how much you play and the house edge of your games."),
      ("Do I get rakeback if I win?","Yes. Rakeback is based on how much you bet, not on whether you win or lose.")])

GUIDES["best-crypto-for-casino-deposits"] = dict(
 title="Best Crypto for Casino Deposits (2026) – BTC vs USDT vs LTC vs ETH",
 desc="Which cryptocurrency is best for online casino deposits and withdrawals? Compare Bitcoin, USDT, Litecoin, Ethereum, Solana and TRON on fees, speed and price stability.",
 h1="Best crypto for <em>casino deposits</em>", crumb="Best crypto for deposits",
 lead="Bitcoin isn't always the best way to fund a crypto casino account. Here's how the most common coins compare on fees, speed and price swings – and which one to pick.",
 body=CMP_CSS + f"""<h2>Quick comparison</h2>
<table class="cmp">{trow(["Coin","Speed","Typical fees","Price stability"],head=True)}{trow(["Bitcoin (BTC)","Slower (minutes to an hour)","Can be high when busy","Volatile"])}{trow(["Tether (USDT)","Fast on TRON/Solana networks","Low on TRON/Solana","Stable (pegged to USD)"])}{trow(["Litecoin (LTC)","Fast","Very low","Volatile"])}{trow(["Ethereum (ETH)","Fast","Varies with network load","Volatile"])}{trow(["Solana (SOL)","Very fast","Very low","Volatile"])}{trow(["TRON (TRX)","Very fast","Very low","Volatile"])}</table>
<h2>Our pick: USDT for most players</h2>
<p>Stablecoins like USDT keep a steady value in dollars, so your balance doesn't rise or fall with crypto prices while you play. Sent on a cheap network like TRON or Solana, transfers are fast and fees are low.</p>
<h2>When to use Litecoin or Solana</h2>
<p>If you want a fast, cheap transfer and don't mind price movement, Litecoin and Solana are popular choices. Many players use them for quick deposits and withdrawals.</p>
<h2>When Bitcoin makes sense</h2>
<p>Bitcoin is accepted everywhere and is often what people already hold. For larger amounts the fee matters less, but transfers can be slower and fees spike when the network is busy.</p>
<h2>Always check the network</h2>
<div class="note"><b>Important:</b> many coins exist on several networks (for example USDT on TRON, Ethereum or Solana). Always send on the exact network the casino's deposit address shows. Sending on the wrong network can mean losing the funds.</div>""",
 faq=[("What is the cheapest crypto for casino deposits?","Coins on low-fee networks such as USDT on TRON or Solana, Litecoin, Solana and TRON usually have the lowest fees."),
      ("Is USDT good for online casinos?","Yes. USDT keeps a stable dollar value, so your balance isn't affected by crypto price swings, and transfers on cheap networks are fast."),
      ("What happens if I send crypto on the wrong network?","The funds may be lost or require manual recovery by the casino, which isn't guaranteed. Always match the network shown on the deposit page."),
      ("Which crypto is fastest for casino withdrawals?","Networks like Solana, TRON and Litecoin typically confirm within seconds to a few minutes. The casino's own processing time also matters.")])

GUIDES["how-to-deposit-crypto-casino"] = dict(
 title="How to Deposit Crypto at an Online Casino (Step by Step, 2026)",
 desc="Step-by-step guide to depositing crypto at an online casino: buying crypto, copying the deposit address, choosing the right network and claiming your bonus.",
 h1="How to deposit <em>crypto</em> at a casino", crumb="How to deposit crypto",
 lead="New to crypto casinos? Here's exactly how to get crypto into your casino account – from buying your first coins to claiming your welcome bonus – without costly mistakes.",
 body="""<h2>Step-by-step</h2>
<ol class="list">
<li><b>Get crypto.</b> Buy crypto on a regulated exchange where you live. USDT, Litecoin or Solana are good choices for low fees.</li>
<li><b>Sign up at the casino with a promo code.</b> Add the code during registration – most codes can't be added afterwards.</li>
<li><b>Open the deposit page.</b> Choose the coin you want to deposit.</li>
<li><b>Choose the network.</b> Pick the same network on the casino and in your exchange or wallet (for example USDT on TRON).</li>
<li><b>Copy the deposit address.</b> Use the copy button or scan the QR code – never type it by hand.</li>
<li><b>Send a small test amount first</b> if it's your first time, then send the rest.</li>
<li><b>Wait for confirmation.</b> Most networks confirm in seconds to minutes; Bitcoin can take longer.</li>
<li><b>Activate your welcome offer</b> if the casino requires it.</li>
</ol>
<h2>Common mistakes to avoid</h2>
<ul class="list"><li>Sending on the wrong network.</li><li>Forgetting the memo/tag for coins that need one (such as XRP).</li><li>Depositing less than the minimum needed for the bonus.</li><li>Not adding the promo code before finishing registration.</li></ul>
<div class="note"><b>Only sign up where the casino accepts players from your country.</b> Accounts from restricted countries can be closed during verification.</div>
<h2>Casinos and their codes</h2>
""" + box("stake") + box("shuffle") + box("gamdom") + box("roobet"),
 faq=[("How long does a crypto casino deposit take?","Usually seconds to a few minutes on fast networks. Bitcoin can take longer depending on network load."),
      ("Is there a minimum crypto deposit?","Yes, each casino and coin has a minimum. Welcome bonuses may require a higher minimum deposit."),
      ("Do I need a wallet to deposit crypto at a casino?","You can send directly from an exchange account or from your own wallet. Make sure the network matches."),
      ("Can I deposit with a card at a crypto casino?","Some casinos offer card purchases of crypto through third-party providers. Fees are usually higher than buying on an exchange.")])

GUIDES["cs2-esports-betting-crypto"] = dict(
 title="CS2 &amp; Esports Betting With Crypto (2026) – Sites, Bonuses &amp; Tips",
 desc="Where to bet on CS2, Dota 2, League of Legends and Valorant with crypto. Esports betting sites, welcome offers, codes and tips – updated {{MONTH}}.",
 h1="CS2 &amp; esports betting <em>with crypto</em>", crumb="Esports betting with crypto",
 lead="Esports betting is one of the fastest-growing parts of crypto gambling. Here's where to bet on CS2 and other esports with crypto, the welcome offers available, and what to keep in mind.",
 body="""<h2>Popular esports to bet on</h2>
<p>The biggest esports betting markets are Counter-Strike 2 (CS2), Dota 2, League of Legends and Valorant. Common bet types include match winner, map winner, handicaps, total maps and outright tournament winners.</p>
<h2>Gamdom – strong for CS2 and esports</h2>
<p>Gamdom is especially popular with CS2 players and has a large esports section alongside regular sports. New players get 15% instant rakeback for 7 days with no wagering.</p>
""" + box("gamdom") + """
<h2>Stake – biggest all-round sportsbook</h2>
<p>Stake covers major esports tournaments as part of one of the largest crypto sportsbooks. New players can claim a 200% first deposit bonus.</p>
""" + box("stake") + """
<h2>Tips for esports betting</h2>
<ul class="list"><li><b>Follow the scene:</b> roster changes, map pools and patches move odds quickly.</li><li><b>Check the format:</b> best-of-one matches are much more unpredictable than best-of-three.</li><li><b>Compare odds</b> across sites before placing larger bets.</li><li><b>Set a budget</b> and stick to it – esports run almost every day, which makes it easy to overspend.</li></ul>""",
 faq=[("Can I bet on CS2 with crypto?","Yes. Crypto sportsbooks such as Gamdom and Stake offer CS2 betting markets and accept crypto deposits."),
      ("What esports can I bet on?","The most common are CS2, Dota 2, League of Legends and Valorant, with many sites also covering smaller titles."),
      ("Which site is best for esports betting?","Gamdom is particularly popular for CS2 and esports, while Stake offers esports as part of a very large sportsbook.")])

GUIDES["house-edge-explained"] = dict(
 title="What Is House Edge? Casino House Edge Explained Simply (2026)",
 desc="What is the house edge in casino games, how is it calculated and how does it affect bonuses, wagering and rakeback? Simple explanation with examples.",
 h1="What is <em>house edge</em>?", crumb="House edge explained",
 lead="The house edge is the casino's built-in advantage on every game. Understanding it helps you judge bonuses, wagering requirements and rakeback offers properly.",
 body=CMP_CSS + f"""<h2>House edge in one sentence</h2>
<p>The house edge is the percentage of each bet the casino expects to keep on average over the long run.</p>
<h2>Example</h2>
<p>A game with a 2% house edge returns on average $98 for every $100 wagered. Over a single session anything can happen, but over thousands of bets results move towards that average. The same idea is often shown as <b>RTP</b> (return to player): a 2% house edge equals 98% RTP.</p>
<h2>Typical ranges</h2>
<table class="cmp">{trow(["Game type","Typical house edge"],head=True)}{trow(["Blackjack (good strategy)","Around 0.5–1%"])}{trow(["Baccarat (banker bet)","Around 1%"])}{trow(["European roulette","2.7%"])}{trow(["American roulette","5.26%"])}{trow(["Slots","Often 2–6% (RTP 94–98%)"])}{trow(["Crypto 'originals' (dice, crash)","Often around 1%"])}</table>
<p>Exact numbers vary by game and rules – many games show their RTP in the game info.</p>
<h2>Why house edge matters for bonuses</h2>
<p>When you clear a wagering requirement, your expected cost is roughly the total wagered times the house edge. Our <a href="../wagering-calculator/">wagering calculator</a> shows this. Rakeback works the other way: it gives you back part of the house edge – try the <a href="../rakeback-calculator/">rakeback calculator</a>.</p>""",
 faq=[("What is a good house edge?","Lower is better for players. Games around 1% or less, like blackjack with good strategy or many crypto originals, are among the lowest."),
      ("Is house edge the same as RTP?","They're two sides of the same number. RTP is what's returned to players on average; house edge is what the casino keeps. 97% RTP = 3% house edge."),
      ("Can you beat the house edge?","Not over the long run in standard casino games. Rakeback and cashback can reduce your cost, but don't remove the edge.")])

EXTRA_TITLES = {
 "wagering-calculator":"Wagering calculator",
 "rakeback-calculator":"Rakeback calculator",
 "best-crypto-for-casino-deposits":"Best crypto for deposits",
 "how-to-deposit-crypto-casino":"How to deposit crypto",
 "cs2-esports-betting-crypto":"CS2 &amp; esports betting",
 "house-edge-explained":"What is house edge?",
}
EXTRA_NEEDS = {"cs2-esports-betting-crypto":"gamdom,stake"}

# ---- Sports betting bonuses page ----
_sb_rows = trow(["Sportsbook","Sports welcome offer","Wagering","Good to know","Code"], head=True) + \
  trow(["<a href=\"../stake/\">Stake</a>","200% first deposit bonus (sports version)","40x on deposit + bonus","From $10. Only bets up to 1% of your deposit count towards wagering.","BONUSVAULT"],"stake") + \
  trow(["<a href=\"../gamdom/\">Gamdom</a>","15% instant rakeback for 7 days","None","Works on sports and esports bets. Activate within 6 hours of sign-up.","DREAMBIG"],"gamdom") + \
  trow(["<a href=\"../shuffle/\">Shuffle</a>","200% deposit match (separate sports bonus)","Varies by region","Sports and casino bonus can't be combined. Minimum odds apply.","BONUSVAULT"],"shuffle") + \
  trow(["<a href=\"../roobet/\">Roobet</a>","No dedicated sports welcome bonus","–","Sportsbook promos are mostly bet insurance and odds boosts.","VAULRBONUS"],"roobet")

GUIDES["sports-betting-bonuses"] = dict(
 title="Crypto Sportsbook Bonus Codes ({{MONTH}}) – Bitcoin Sports Welcome Offers",
 desc="Compare crypto sportsbook welcome bonuses: Stake 200% sports bonus, Gamdom 15% rakeback on sports bets, Shuffle's sports match and Roobet. Wagering, odds rules and codes.",
 h1="Crypto sports betting <em>bonuses</em>", crumb="Sports betting bonuses",
 lead="Not every crypto casino has a real welcome offer for sports bettors. Here's what Stake, Gamdom, Shuffle and Roobet actually give you when you sign up to bet on sports – and the rules that decide whether the bonus is worth it.",
 body=CMP_CSS + f"""<h2>Sports welcome offers side by side</h2>
<table class="cmp">{_sb_rows}</table>
<p class="terms">Offers can vary by country. The offer shown on the sportsbook's own sign-up page always applies.</p>

<h2>Stake – biggest sports deposit bonus</h2>
<p>Stake's welcome offer comes in a sports version: a 200% match on your first deposit, from $10. The catch is 40x wagering on deposit plus bonus, and only bets up to 1% of your deposit count towards it – so the bonus suits bettors who place many small bets rather than a few big ones.</p>
""" + box("stake") + f"""
<h2>Gamdom – best for sports bettors who hate wagering</h2>
<p>Gamdom skips the deposit match and gives 15% instant rakeback for your first 7 days. It counts on sports and esports bets as well as casino games, and there's no wagering, so what you get back is yours. Activate it soon after signing up – the window is short.</p>
""" + box("gamdom") + f"""
<h2>Shuffle – separate sports bonus</h2>
<p>Shuffle offers a deposit match that you pick as either a sports or a casino bonus – they can't be combined. Wagering and minimum odds differ between regions, so read the bonus terms on Shuffle before you deposit.</p>
""" + box("shuffle") + f"""
<h2>Roobet – no sports welcome bonus</h2>
<p>Roobet has a big sportsbook with live betting and esports, but no dedicated sports welcome offer. Its welcome cashback is aimed at casino play, and sports promos are mostly bet insurance and odds boosts on selected matches.</p>

<h2>How to judge a sports betting bonus</h2>
<ul class="list">
<li><b>Wagering multiplier:</b> 40x on a deposit bonus means a lot of betting before you can withdraw. Check whether it applies to the bonus only or deposit plus bonus. Try our <a href="../wagering-calculator/">wagering calculator</a>.</li>
<li><b>Minimum odds:</b> many sports bonuses only count bets above certain odds, such as 1.30 or higher.</li>
<li><b>Max bet rules:</b> some offers only count bets up to a share of your deposit.</li>
<li><b>Bet types:</b> parlays, cash-outs and void bets often don't count.</li>
<li><b>No-wagering alternatives:</b> rakeback and cashback give less up front but are usually withdrawable straight away.</li>
</ul>
<div class="note"><b>Bet responsibly.</b> A bonus never changes the odds in your favour. Set a budget before you start and don't chase losses.</div>""",
 faq=[("Which crypto sportsbook has the best welcome bonus?","Stake has the biggest sports deposit bonus (200%), but with 40x wagering on deposit plus bonus. Gamdom's 15% rakeback is smaller but has no wagering."),
      ("Can I use a casino bonus for sports betting?","It depends on the site. Stake has a sports version of its welcome offer, and Gamdom's rakeback works on sports bets. Shuffle's sports and casino bonuses are separate."),
      ("Does Roobet have a sports welcome bonus?","Roobet doesn't currently have a dedicated sports welcome offer. Its sportsbook promos are mainly bet insurance and odds boosts."),
      ("What are minimum odds on a betting bonus?","Many sportsbooks only count bets above a certain price, often around 1.30, towards the bonus wagering requirement.")])

EXTRA_TITLES["sports-betting-bonuses"] = "Sports betting bonuses"
