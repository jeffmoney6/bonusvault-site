# Batch 2 long-tail pages (Dec 2026). Executed inside build_guides.py
# (has GUIDES, box, trow, CMP_CSS, CALC_CSS, OG, EXTRA_TITLES, EXTRA_NEEDS).
# Facts checked 3 Dec 2026: Stake terms as reported by CryptoSlate, SI, Casino.org, SBR;
# Stake ownership/licence (Wikipedia, CryptoSlate); Alberta market and Stake Canada (Covers, Casino.org);
# Roobet cashback (Casino.org, The Spike, OddsPortal); Shuffle bonus process (VIP-Grinders, WorldPokerDeals).

_EDGE_OPTS = ('<option value="1">Originals (about 1% edge)</option>'
              '<option value="3.5" selected>Slots (about 3.5% edge)</option>'
              '<option value="1.5">Live casino tables (about 1.5% edge)</option>'
              '<option value="5">Sports bets (about 5% margin)</option>')
_CALC_X = '<style>.res3{grid-template-columns:repeat(3,1fr)}@media(max-width:640px){.res3{grid-template-columns:1fr}}.calc .hint{font-size:13px;color:var(--muted);margin-top:4px}#gr-msg,#sw2-msg,#rc-msg,#dp-msg{margin-top:12px;font-weight:600}</style>'

# ---------- 1. Gamdom rakeback calculator ----------
_GR = CALC_CSS + _CALC_X + """
<div class="calc">
  <div class="row">
    <div><label for="gr-w">Total you'll wager in your first 7 days ($)</label><input id="gr-w" type="number" min="0" value="5000"><div class="hint">Wagered = every bet added up, not your deposit.</div></div>
    <div><label for="gr-g">What you'll mostly play</label><select id="gr-g">""" + _EDGE_OPTS + """</select></div>
    <div><label for="gr-e">House edge (%)</label><input id="gr-e" type="number" min="0" step="0.1" value="3.5"></div>
    <div><label for="gr-r">Rakeback rate (%)</label><input id="gr-r" type="number" min="0" max="100" step="1" value="15"><div class="hint">15% with code dreambig for the first 7 days.</div></div>
  </div>
  <div class="res res3">
    <div><span>Expected house edge</span><b id="gr-1">$175</b></div>
    <div><span>Your rakeback</span><b id="gr-2">$26</b></div>
    <div><span>Expected net cost</span><b id="gr-3">$149</b></div>
  </div>
  <p id="gr-msg"></p>
  <p class="terms" style="margin-top:8px">Expected values only. Real results swing a lot either way; rakeback is paid whether you win or lose.</p>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i)}, f=function(n){return '$'+(Math.round(n*100)/100).toLocaleString('en-US',{maximumFractionDigits:2})};
  $('gr-g').addEventListener('change',function(){$('gr-e').value=$('gr-g').value;calc()});
  function calc(){
    var w=+$('gr-w').value||0, e=(+$('gr-e').value||0)/100, r=(+$('gr-r').value||0)/100, edge=w*e, rb=edge*r;
    $('gr-1').textContent=f(edge); $('gr-2').textContent=f(rb); $('gr-3').textContent=f(edge-rb);
    $('gr-msg').textContent='That is '+(w>0?(rb/w*100).toFixed(2):'0')+'% of everything you wager coming back as rakeback.';
  }
  ['gr-w','gr-e','gr-r'].forEach(function(i){$(i).addEventListener('input',calc)}); calc();
})();
</script>"""

GUIDES["gamdom-rakeback-calculator"] = dict(
 title="Gamdom Rakeback Calculator ({{MONTH}}) – What 15% Rakeback Pays",
 desc="Free Gamdom rakeback calculator: enter your wagers and game type to see what Gamdom's 15% instant rakeback (code dreambig) pays back in your first 7 days – with no wagering.",
 h1="Gamdom <em>rakeback</em> calculator", crumb="Gamdom rakeback calculator",
 lead="Gamdom's welcome offer returns 15% of the house edge on every bet for your first 7 days. Enter how much you'll wager and what you play to see what that's actually worth.",
 body=_GR + CMP_CSS + f"""<h2>How Gamdom rakeback is calculated</h2>
<p>Rakeback is a share of the casino's expected profit, not of your stake: <b>amount wagered × house edge × 15%</b>. Wager $5,000 on slots with a 3.5% edge and the expected house edge is $175 – 15% of that is about $26, paid back whether you win or lose.</p>
<table class="cmp">{trow(["You wager","Originals (1%)","Slots (3.5%)","Sports (5%)"],head=True)}{trow(["$1,000","$1.50","$5.25","$7.50"])}{trow(["$5,000","$7.50","$26.25","$37.50"])}{trow(["$20,000","$30","$105","$150"])}</table>
<h2>Why it's still worth having</h2>
<ul class="list"><li><b>No wagering:</b> the rakeback is real balance you can withdraw.</li><li><b>It never makes play profitable on its own:</b> 15% back means you still face 85% of the house edge.</li><li><b>Low-edge games return less rakeback</b> but also cost less – Originals at 1% are cheaper to play than slots, even after rakeback.</li></ul>
<p>Want to claim it? Follow <a href="../how-to-claim-gamdom-bonus/">how to claim the Gamdom bonus</a>, or compare with other offers on <a href="../rakeback-explained/">rakeback explained</a>.</p>
{box("gamdom")}""",
 faq=[("How much is Gamdom's 15% rakeback worth?","15% of the house edge on your bets. On $5,000 of slots at a 3.5% edge, that's about $26 back."),
      ("Is Gamdom rakeback paid on losing bets?","Yes. Rakeback is paid on every bet, win or lose, during your first 7 days."),
      ("Does Gamdom rakeback have wagering?","No. It can be withdrawn straight away."),
      ("How do I get 15% rakeback at Gamdom?","Sign up with code dreambig and activate the welcome offer in your Rewards section soon after creating your account.")])

# ---------- 2. Stake welcome bonus explained ----------
_SW = CALC_CSS + _CALC_X + """
<div class="calc">
  <div class="row">
    <div><label for="sw2-d">Your first deposit ($)</label><input id="sw2-d" type="number" min="10" value="100"></div>
    <div><label for="sw2-g">What you'll mostly play</label><select id="sw2-g">""" + _EDGE_OPTS + """</select></div>
    <div><label for="sw2-e">House edge (%)</label><input id="sw2-e" type="number" min="0" step="0.1" value="3.5"></div>
  </div>
  <div class="res res3">
    <div><span>Bonus (200%)</span><b id="sw2-1">$200</b></div>
    <div><span>Total to wager (40×)</span><b id="sw2-2">$12,000</b></div>
    <div><span>Max qualifying bet (1%)</span><b id="sw2-3">$1</b></div>
  </div>
  <p id="sw2-msg"></p>
  <p class="terms" style="margin-top:8px">Based on reported terms: 200% match from $10, 40x on deposit + bonus, bets count up to 1% of the deposit. The maximum bonus varies by region – Stake's own confirmation applies.</p>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i)}, f=function(n){return '$'+Math.round(n).toLocaleString('en-US')};
  $('sw2-g').addEventListener('change',function(){$('sw2-e').value=$('sw2-g').value;calc()});
  function calc(){
    var d=+$('sw2-d').value||0, e=(+$('sw2-e').value||0)/100, b=d*2, w=(d+b)*40, mx=d*0.01, cost=w*e;
    $('sw2-1').textContent=f(b); $('sw2-2').textContent=f(w); $('sw2-3').textContent='$'+(Math.round(mx*100)/100).toLocaleString('en-US');
    var bets = mx>0 ? Math.ceil(w/mx) : 0;
    $('sw2-msg').textContent = d<10 ? 'The minimum deposit for the bonus is $10.' :
      'At the 1% cap that is at least '+bets.toLocaleString('en-US')+' bets. Expected house edge on '+f(w)+' of play: about '+f(cost)+' – '+(cost>b?'more than':'less than')+' the '+f(b)+' bonus.';
  }
  ['sw2-d','sw2-e'].forEach(function(i){$(i).addEventListener('input',calc)}); calc();
})();
</script>"""

GUIDES["stake-welcome-bonus-explained"] = dict(
 title="Stake Welcome Bonus Explained ({{MONTH}}) – How Much You Must Wager",
 desc="Stake's 200% welcome bonus explained: 40x on deposit + bonus, the 1% max bet, KYC level 2 and a calculator showing exactly how much you have to wager before you can withdraw.",
 h1="Stake welcome bonus <em>explained</em>", crumb="Stake welcome bonus explained",
 lead="Stake's 200% match looks simple, but the 40x applies to your deposit and the bonus together, and only small bets count. Enter your deposit to see what you'd really have to wager.",
 body=_SW + CMP_CSS + f"""<h2>The terms in plain English</h2>
<table class="cmp">{trow(["Term","What it means"],head=True)}{trow(["200% match","Deposit $100, get $200 bonus – $300 to play with."])}{trow(["40x on deposit + bonus","40 × $300 = $12,000 in qualifying bets before you can withdraw."])}{trow(["1% max bet","Only bets up to 1% of your deposit ($1 on a $100 deposit) count towards wagering."])}{trow(["KYC level 2","Stake verifies your identity before adding the bonus."])}{trow(["Added by support","Ask live chat for the bonus after your first deposit."])}{trow(["Excluded games","Some games and studios don't count; Stake doesn't publish the full list."])}</table>
<h2>Is the Stake bonus worth it?</h2>
<p>On paper, 40x on deposit plus bonus equals 120 times your deposit. On slots with a 3.5% edge, the expected cost of that much play is higher than the bonus itself – so the bonus mainly gives you more playing time, not an edge. It suits players who would bet small amounts many times anyway, such as on Stake Originals with about a 1% edge.</p>
<div class="note"><b>Skipping the match is a valid choice.</b> The code BONUSVAULT still activates rakeback from your first bet, and Stake's VIP rewards start at Bronze. See the <a href="../stake-weekly-bonus-calculator/">weekly bonus calculator</a>.</div>
<h2>How to claim it</h2>
<p>Enter BONUSVAULT at sign-up (or within 24 hours under Settings › Offers), complete KYC level 2, deposit from $10 and ask live support for the bonus. Step by step: <a href="../where-to-enter-stake-promo-code/">where to enter the Stake promo code</a>.</p>
{box("stake")}""",
 faq=[("How much do I have to wager for the Stake bonus?","40 times your deposit plus the bonus. A $100 deposit with a $200 bonus means $12,000 in qualifying bets."),
      ("What is the max bet with the Stake bonus?","Bets count towards wagering only up to 1% of your deposit."),
      ("Do I need KYC for the Stake welcome bonus?","Yes, Stake requires KYC level 2 before the bonus is added."),
      ("Is the Stake welcome bonus worth it?","It adds playing time, but on high-edge games the expected cost of 40x wagering exceeds the bonus. Many players use the code just for rakeback and VIP rewards.")])

# ---------- 3. Is Stake legit? ----------
GUIDES["is-stake-legit"] = dict(
 title="Is Stake Legit? ({{MONTH}}) – Licence, Owners, Payouts &amp; Red Flags",
 desc="Is Stake.com legit and safe? Who owns it, which licence it holds, how withdrawals and KYC work, and the honest downsides – checked December 2026.",
 h1="Is Stake <em>legit</em>?", crumb="Is Stake legit?",
 lead="Short answer: yes – Stake is a long-running, licensed crypto casino with a known owner. But a Curaçao licence offers less protection than strict regulators, and there are rules that catch players out. Here's the full picture.",
 body=CMP_CSS + f"""<h2>The facts</h2>
<table class="cmp">{trow(["","Stake.com"],head=True)}{trow(["Launched","2017"])}{trow(["Founders","Ed Craven and Bijan Tehrani"])}{trow(["Operator","Medium Rare N.V., Curaçao"])}{trow(["Licence","Curaçao Gaming Authority, OGL/2024/1451/0918"])}{trow(["Local licences","Separate licensed sites in Mexico, Colombia, Peru and Alberta (Canada)"])}{trow(["Sponsorships","Including UFC and Everton FC"])}{trow(["Crypto withdrawals","No published maximum"])}</table>
<h2>Why Stake is considered legit</h2>
<ul class="list">
<li><b>Known owners and company.</b> Stake is run by Medium Rare N.V. and was founded by Ed Craven and Bijan Tehrani, who also run game studio Easygo.</li>
<li><b>Licensed.</b> It holds its own Curaçao Gaming Authority licence, and runs locally licensed versions in several regulated markets.</li>
<li><b>Track record.</b> Nearly a decade of operation and some of the biggest sports sponsorships in the industry.</li>
<li><b>Provably fair Originals.</b> Stake's in-house games let you verify each result.</li>
</ul>
<h2>The honest downsides</h2>
<ul class="list">
<li><b>Curaçao is a lighter licence.</b> It offers less player protection and dispute help than regulators like the UK Gambling Commission.</li>
<li><b>KYC can come later.</b> You can often play with basic details, but larger withdrawals and the welcome bonus need ID verification. Verify early to avoid delays.</li>
<li><b>VPN use gets accounts closed.</b> Playing from a restricted country breaks Stake's terms and can mean lost winnings.</li>
<li><b>Mixed user reviews.</b> Complaints usually involve verification, bonus terms or restricted countries.</li>
<li><b>Tough bonus terms.</b> 40x on deposit plus bonus – see <a href="../stake-welcome-bonus-explained/">Stake welcome bonus explained</a>.</li>
</ul>
<h2>How to play safely at Stake</h2>
<ul class="list"><li>Only sign up if Stake accepts players from where you live.</li><li>Complete verification before you deposit large amounts.</li><li>Use two-factor authentication.</li><li>Set deposit limits – see <a href="../responsible-gambling/">responsible gambling</a>.</li></ul>
{box("stake")}""",
 faq=[("Is Stake legit?","Yes. Stake has operated since 2017, is run by Medium Rare N.V. and holds a Curaçao Gaming Authority licence (OGL/2024/1451/0918)."),
      ("Who owns Stake?","Stake was founded by Ed Craven and Bijan Tehrani and is operated by Medium Rare N.V. in Curaçao."),
      ("Is Stake safe to withdraw from?","Crypto withdrawals have no published maximum, but larger withdrawals can require ID verification. Verifying early avoids delays."),
      ("Why do some people say Stake is a scam?","Most complaints involve verification, bonus terms or players from restricted countries. Following the terms and verifying early avoids most problems.")])

# ---------- 4. Roobet cashback ----------
_RC = CALC_CSS + _CALC_X + """
<div class="calc">
  <div class="row">
    <div><label for="rc-l">Net loss on one day ($)</label><input id="rc-l" type="number" min="0" value="300"><div class="hint">Your losses minus your wins that day.</div></div>
    <div><label for="rc-d">Days like this in your first week</label><input id="rc-d" type="number" min="1" max="7" value="3"></div>
  </div>
  <div class="res res3">
    <div><span>Cashback per day</span><b id="rc-1">$60</b></div>
    <div><span>Total cashback</span><b id="rc-2">$180</b></div>
    <div><span>Still lost</span><b id="rc-3">$720</b></div>
  </div>
  <p id="rc-msg"></p>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i)}, f=function(n){return '$'+Math.round(n).toLocaleString('en-US')};
  function calc(){
    var l=Math.max(0,+$('rc-l').value||0), d=Math.min(7,Math.max(1,+$('rc-d').value||1)), c=Math.min(l*0.2,200), tot=Math.min(c*d,1400);
    $('rc-1').textContent=f(c); $('rc-2').textContent=f(tot); $('rc-3').textContent=f(l*d-tot);
    $('rc-msg').textContent = l*0.2>200 ? 'You hit the $200 daily cap – losses above $1,000 a day get no extra cashback.' : 'Cashback is 20% of each day\\'s net loss, up to $200 per day.';
  }
  ['rc-l','rc-d'].forEach(function(i){$(i).addEventListener('input',calc)}); calc();
})();
</script>"""

GUIDES["roobet-cashback"] = dict(
 title="Roobet Cashback ({{MONTH}}) – 20% for 7 Days Explained + Calculator",
 desc="How Roobet's 20% cashback for your first 7 days works: daily $200 cap, $1,400 total, when it's paid, a cashback calculator – and what existing Roobet users can get.",
 h1="Roobet <em>cashback</em> explained", crumb="Roobet cashback",
 lead="New Roobet accounts get 20% of their daily net losses back for 7 days, with no wagering. Here's how the caps work, when it's paid, and what's left for existing players.",
 body=_RC + CMP_CSS + f"""<h2>How Roobet's 7 days of cashback works</h2>
<table class="cmp">{trow(["Rule","Detail"],head=True)}{trow(["Rate","20% of your net losses each day"])}{trow(["Daily cap","$200 (reached at $1,000 net loss)"])}{trow(["Total cap","$1,400 over 7 days"])}{trow(["Minimum deposit","$5"])}{trow(["Wagering","None"])}{trow(["Payout","Once per business day; weekends can take up to 2 business days"])}</table>
<p>Cashback only applies to days you finish down. Win on a day and there's nothing to pay back for it – which is how it should be.</p>
<div class="note"><b>Cashback softens losses, it doesn't prevent them.</b> At the $200 daily cap you've still lost $800 that day.</div>
<h2>Roobet for existing users</h2>
<p>The 20% cashback is for new accounts only, and there's no promo code that gives it to an existing account. Existing players are rewarded through <b>RooWards</b> (rakeback-style rewards that grow with your play), Roobet's weekly raffles and its own promotions. Higher tiers bring better rates and, eventually, VIP invitations.</p>
<h2>How to get it</h2>
<p>Sign up with code vaulrbonus and deposit from $5 – step by step: <a href="../how-to-claim-roobet-bonus/">how to claim the Roobet bonus</a>. Compare it with Stake on <a href="../stake-vs-roobet/">Stake vs Roobet</a>.</p>
{box("roobet")}""",
 faq=[("How does Roobet cashback work?","New accounts get 20% of their net losses back each day for the first 7 days, up to $200 per day and $1,400 in total, with no wagering."),
      ("When is Roobet cashback paid?","Once per business day. Cashback from a weekend can take up to two business days."),
      ("Is there Roobet cashback for existing users?","The 20% welcome cashback is for new accounts only. Existing players get RooWards rewards, weekly raffles and other promotions."),
      ("Does Roobet cashback have wagering?","No. It can be withdrawn or used to keep playing.")])

# ---------- 5. How much to deposit: Stake vs Shuffle ----------
_DP = CALC_CSS + _CALC_X + """
<div class="calc">
  <div class="row">
    <div><label for="dp-d">Deposit you're considering ($)</label><input id="dp-d" type="number" min="0" value="100"></div>
  </div>
  <div style="overflow-x:auto"><table class="cmp" style="margin-top:14px"><tr><th></th><th>Stake</th><th>Shuffle</th></tr>
  <tr><td>Qualifies for bonus?</td><td id="dp-s1"></td><td id="dp-h1"></td></tr>
  <tr><td>Bonus (200%)</td><td id="dp-s2"></td><td id="dp-h2"></td></tr>
  <tr><td>To wager (40× dep. + bonus)</td><td id="dp-s3"></td><td id="dp-h3"></td></tr></table></div>
  <p id="dp-msg"></p>
  <p class="terms">Maximum bonus amounts vary by region and change over time – the figure each casino confirms applies.</p>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i)}, f=function(n){return '$'+Math.round(n).toLocaleString('en-US')};
  function row(d,min,p){var ok=d>=min;$(p+'1').textContent=ok?'Yes':'No – minimum '+f(min);$(p+'2').textContent=ok?f(d*2):'–';$(p+'3').textContent=ok?f(d*3*40):'–';return ok}
  function calc(){var d=+$('dp-d').value||0, s=row(d,10,'dp-s'), h=row(d,100,'dp-h');
    $('dp-msg').textContent = !s ? 'Neither casino\\'s bonus applies below $10.' : (!h ? 'Only Stake\\'s bonus applies at this amount.' : 'Both qualify – the wagering is the same at both: '+f(d*120)+'.');}
  $('dp-d').addEventListener('input',calc); calc();
})();
</script>"""

GUIDES["stake-shuffle-minimum-deposit"] = dict(
 title="How Much to Deposit at Stake or Shuffle ({{MONTH}}) – Minimums &amp; Bonus Math",
 desc="Minimum deposit for the Stake and Shuffle welcome bonus ($10 vs $100), how much bonus you get, how much you must wager, and a calculator to pick the right deposit.",
 h1="How much should you <em>deposit</em> at Stake or Shuffle?", crumb="Stake and Shuffle minimum deposit",
 lead="Both casinos give a 200% match with the same 40x wagering on deposit plus bonus. The difference is the entry point: $10 at Stake, $100 at Shuffle. Enter an amount to compare.",
 body=_DP + CMP_CSS + f"""<h2>Minimums at a glance</h2>
<table class="cmp">{trow(["","Stake","Shuffle"],head=True)}{trow(["Minimum deposit for bonus","$10","$100"])}{trow(["Match","200%","200%"])}{trow(["Wagering","40x on deposit + bonus","40x on deposit + bonus"])}{trow(["KYC before bonus","Level 2","Level 1"])}{trow(["How it's added","Live support after deposit","Live support after deposit, before first bet"])}{trow(["Code","BONUSVAULT","BONUSVAULT"])}</table>
<h2>Bigger isn't automatically better</h2>
<p>Because wagering is 120 times your deposit at both casinos, a bigger deposit means a much bigger playthrough: $100 needs $12,000 in bets, $1,000 needs $120,000. Deposit what you'd be comfortable losing – the bonus should extend your play, not push you to deposit more.</p>
<ul class="list"><li><b>Under $100:</b> only Stake's bonus applies.</li><li><b>$100 or more:</b> both qualify; Shuffle has lighter KYC, Stake caps each qualifying bet at 1% of your deposit.</li><li><b>Not sure about wagering?</b> Gamdom's rakeback and Roobet's cashback have none – see <a href="../no-wagering-casino-bonuses/">no-wagering bonuses</a>.</li></ul>
<p>More detail: <a href="../stake-vs-shuffle/">Stake vs Shuffle</a>, <a href="../stake-welcome-bonus-explained/">Stake welcome bonus explained</a> and <a href="../how-to-claim-shuffle-bonus/">how to claim the Shuffle bonus</a>.</p>
{box("stake")}{box("shuffle")}""",
 faq=[("What is the minimum deposit at Stake for the bonus?","$10."),
      ("What is the minimum deposit at Shuffle for the bonus?","$100."),
      ("How much do I have to wager at Stake and Shuffle?","At both, 40 times your deposit plus the bonus – 120 times your deposit. A $100 deposit means $12,000 in bets."),
      ("Should I deposit the maximum to get the biggest bonus?","Not necessarily. Wagering grows with your deposit, so only deposit what you can afford to lose.")])

# ---------- 6. Stake promo code Canada ----------
GUIDES["stake-promo-code-canada"] = dict(
 title="Stake Promo Code Canada ({{MONTH}}) – BONUSVAULT (Not Ontario or Alberta)",
 desc="Stake promo code for Canada: BONUSVAULT on stake.com for provinces outside Ontario and Alberta. Why Ontario and Alberta are different, the welcome bonus terms and how to claim.",
 h1="Stake promo code <em>Canada</em>", crumb="Stake promo code Canada",
 lead="Stake.com accepts players in most of Canada, but not Ontario or Alberta, which have their own regulated markets. If you're elsewhere in Canada, here's how the code works.",
 body=CMP_CSS + f"""<div class="note"><b>Ontario and Alberta: this code isn't for you.</b> Ontario regulates online casinos through its own licensing system, and stake.com doesn't accept Ontario players. Alberta opened a regulated market on 13 July 2026, and Stake now serves Albertans through its locally licensed Stake Canada site, with its own terms. BonusVault doesn't show stake.com offers in either province.</div>
<h2>Stake promo code for the rest of Canada</h2>
<table class="cmp">{trow(["","Details"],head=True)}{trow(["Promo code","BONUSVAULT"])}{trow(["Welcome offer","200% first deposit match"])}{trow(["Minimum deposit","$10"])}{trow(["Wagering","40x on deposit + bonus"])}{trow(["Max qualifying bet","1% of deposit"])}{trow(["KYC","Level 2 before the bonus"])}{trow(["Where it works","Canadian provinces and territories except Ontario and Alberta"])}</table>
<h2>How to claim it</h2>
<ol class="list"><li>Use the button on this page – the code BONUSVAULT is copied and added automatically.</li><li>Create your account (or add the code under Settings › Offers within 24 hours).</li><li>Complete KYC level 2 and deposit from $10 in crypto.</li><li>Ask live support for the 200% bonus.</li></ol>
<p>Full details: <a href="../where-to-enter-stake-promo-code/">where to enter the Stake promo code</a> and <a href="../stake-welcome-bonus-explained/">what the 40x wagering means</a>.</p>
<h2>Know your province's rules</h2>
<p>Gambling in Canada is regulated province by province, and the rules are changing as more provinces open licensed markets. Check what applies where you live before you sign up – and never use a VPN, which breaks Stake's terms.</p>
{box("stake")}""",
 faq=[("What is the Stake promo code in Canada?","BONUSVAULT, for stake.com in Canadian provinces and territories outside Ontario and Alberta."),
      ("Can I use Stake in Ontario?","No. Stake.com doesn't accept players from Ontario, which has its own licensed market."),
      ("Can I use Stake in Alberta?","Alberta opened a regulated market in July 2026, and Stake serves Albertans through its locally licensed Stake Canada site with its own terms. Our stake.com code doesn't apply there."),
      ("What is the Stake welcome bonus in Canada?","A 200% first deposit match from $10, with 40x wagering on deposit plus bonus.")])

for _s, _t, _n in [("gamdom-rakeback-calculator","Gamdom rakeback calculator","gamdom"),
                   ("stake-welcome-bonus-explained","Stake welcome bonus explained","stake"),
                   ("is-stake-legit","Is Stake legit?","stake"),
                   ("roobet-cashback","Roobet cashback explained","roobet"),
                   ("stake-shuffle-minimum-deposit","How much to deposit at Stake or Shuffle","stake,shuffle"),
                   ("stake-promo-code-canada","Stake promo code Canada","stake")]:
    EXTRA_TITLES[_s] = _t
    EXTRA_NEEDS[_s] = _n
