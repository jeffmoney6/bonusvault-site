# Stake long-tail pages. Executed inside build_guides.py (has GUIDES, box, trow, CMP_CSS, CALC_CSS, OG).
# Facts checked against Stake's help center (VIP program overview, "How to get my welcome offer"), Nov 2026.

_HELP_VIP = "https://intercom.help/stake-casino/en/articles/4793501-stake-vip-program-overview"
_HELP_WELCOME = "https://intercom.help/stake-casino/en/articles/5091363-how-to-get-my-welcome-offer"

_VIP_ROWS = trow(["VIP level", "Total wagered", "What unlocks"], head=True) + \
  trow(["Bronze", "$10,000", "Rakeback, weekly boost, monthly bonus"]) + \
  trow(["Silver", "$50,000", "Same as Bronze, bigger base amounts"]) + \
  trow(["Gold", "$100,000", "Same as Bronze, bigger base amounts"]) + \
  trow(["Platinum", "$250,000", "Daily reload added"]) + \
  trow(["Platinum II–III", "$500,000 – $1M", "Bigger reloads"]) + \
  trow(["Platinum IV–VI", "$2.5M – $10M", "Dedicated VIP host"]) + \
  trow(["Diamond", "$25M+", "Customised benefits"])

STAKE_WEEKLY_CALC = CALC_CSS + """
<style>.res4{grid-template-columns:repeat(3,1fr)}@media(max-width:640px){.res4{grid-template-columns:1fr}}.calc .hint{font-size:13px;color:var(--muted);margin-top:4px}
.calc fieldset{border:2px dashed var(--ink);border-radius:6px;padding:14px;margin-top:16px}
.calc legend{font-weight:700;padding:0 6px}#sw-msg{margin-top:12px;font-weight:600}</style>
<div class="calc">
  <div class="row">
    <div><label for="sw-w">Wagered in the last 7 days ($)</label><input id="sw-w" type="number" min="0" value="20000"></div>
    <div><label for="sw-g">What you mostly played</label><select id="sw-g">
      <option value="1">Stake Originals (about 1% edge)</option>
      <option value="3.5" selected>Slots (about 3.5% edge)</option>
      <option value="1.5">Live casino tables (about 1.5% edge)</option>
      <option value="5">Sports bets (about 5% margin)</option></select></div>
    <div><label for="sw-t">Total wagered on your account ever ($)</label><input id="sw-t" type="number" min="0" value="60000"><div class="hint">Used to check your VIP level. Bronze starts at $10,000.</div></div>
    <div><label for="sw-e">House edge (%) – edit if you know it</label><input id="sw-e" type="number" min="0" step="0.1" value="3.5"></div>
  </div>
  <fieldset><legend>Optional: make it personal</legend>
    <div class="row">
      <div><label for="sw-pb">A weekly boost you received ($)</label><input id="sw-pb" type="number" min="0" placeholder="e.g. 25"></div>
      <div><label for="sw-pw">What you wagered that week ($)</label><input id="sw-pw" type="number" min="0" placeholder="e.g. 15000"></div>
    </div>
    <div class="hint">With one real boost, the calculator uses your own ratio instead of a rough range.</div>
  </fieldset>
  <div class="res res4">
    <div><span>Expected house edge cost</span><b id="sw-r1">$700</b></div>
    <div><span>Rakeback (5% of edge)</span><b id="sw-r2">$35</b></div>
    <div><span>Weekly boost estimate</span><b id="sw-r3">$35–$105</b></div>
  </div>
  <p id="sw-msg"></p>
  <p class="terms" style="margin-top:8px">Stake doesn't publish its weekly boost formula. The rough range assumes the boost returns 5–15% of the expected house edge on your week's play; Stake also adds a base amount tied to your VIP level. Treat the result as a ballpark, not a promise.</p>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i)};
  var f=function(n){return '$'+Math.round(n).toLocaleString('en-US')};
  var levels=[[1e9,'Obsidian'],[5e8,'Diamond V'],[2.5e8,'Diamond IV'],[1e8,'Diamond III'],[5e7,'Diamond II'],[2.5e7,'Diamond'],[1e7,'Platinum VI'],[5e6,'Platinum V'],[2.5e6,'Platinum IV'],[1e6,'Platinum III'],[5e5,'Platinum II'],[2.5e5,'Platinum'],[1e5,'Gold'],[5e4,'Silver'],[1e4,'Bronze']];
  $('sw-g').addEventListener('change',function(){ $('sw-e').value=$('sw-g').value; calc(); });
  function calc(){
    var w=+$('sw-w').value||0, e=(+$('sw-e').value||0)/100, tot=+$('sw-t').value||0;
    var pb=+$('sw-pb').value||0, pw=+$('sw-pw').value||0;
    var cost=w*e, lvl=null;
    for(var i=0;i<levels.length;i++){ if(tot>=levels[i][0]){ lvl=levels[i][1]; break; } }
    $('sw-r1').textContent=f(cost);
    if(!lvl){
      $('sw-r2').textContent='$0'; $('sw-r3').textContent='Not yet';
      $('sw-msg').textContent='Weekly boosts start at Bronze. You need '+f(1e4-tot)+' more in total wagers to reach it.';
      return;
    }
    $('sw-r2').textContent=f(cost*0.05);
    if(pb>0 && pw>0){
      $('sw-r3').textContent=f(pb*(w/pw));
      $('sw-msg').textContent='VIP level: '+lvl+'. Estimate based on your own past boost ('+f(pb)+' on '+f(pw)+' wagered).';
    } else {
      $('sw-r3').textContent=f(cost*0.05)+'–'+f(cost*0.15);
      $('sw-msg').textContent='VIP level: '+lvl+'. Add one of your past boosts above for a personal estimate.';
    }
  }
  ['sw-w','sw-e','sw-t','sw-pb','sw-pw'].forEach(function(i){ $(i).addEventListener('input',calc); });
  calc();
})();
</script>"""

GUIDES["stake-weekly-bonus-calculator"] = dict(
 title="Stake Weekly Bonus Calculator ({{MONTH}}) – Estimate Your Weekly Boost",
 desc="Free Stake weekly bonus calculator. Estimate your Stake weekly boost from last week's wagers, game type and VIP level, plus how the weekly bonus works and when it's paid.",
 h1="Stake <em>weekly bonus</em> calculator", crumb="Stake weekly bonus calculator",
 lead="Stake's weekly boost depends on how much you wagered in the last 7 days and your VIP level. Stake doesn't publish the exact formula, so this calculator gives an honest ballpark – and a personal estimate if you add one boost you've already received.",
 body=STAKE_WEEKLY_CALC + CMP_CSS + f"""<h2>How the Stake weekly boost works</h2>
<p>According to <a href="{_HELP_VIP}" target="_blank" rel="noopener">Stake's VIP program page</a>, the weekly boost is calculated from your wagering over the previous 7 days plus a base amount tied to your VIP level. The more you wagered, the higher the boost.</p>
<ul class="list">
<li><b>Who gets it:</b> players at Bronze VIP or higher. Bronze starts at $10,000 in total wagers.</li>
<li><b>When:</b> every Saturday at 12:30 GMT.</li>
<li><b>Where:</b> posted in Stake's VIP-only Telegram group, which you're invited to when you reach Bronze.</li>
</ul>
<h2>Stake VIP levels</h2>
<table class="cmp">{_VIP_ROWS}</table>
<p>Source: <a href="{_HELP_VIP}" target="_blank" rel="noopener">Stake help center</a>. The monthly bonus is paid by email around the 15th, so make sure your email address is confirmed.</p>
<h2>Why no calculator can be exact</h2>
<p>Every "Stake weekly bonus calculator" online is an estimate, including this one. Stake keeps the formula private and the base amount per VIP level isn't public. What you <i>can</i> calculate exactly is the expected house edge on your play – wagered amount × house edge – which is what the boost and rakeback are partly giving back.</p>
<div class="note"><b>Don't wager more to chase a bigger boost.</b> The boost only returns a small slice of the expected loss on extra play. Wagering an extra $10,000 on slots costs about $350 in expected house edge, far more than any boost it adds.</div>
<h2>Not a Stake player yet?</h2>
<p>New players can use code BONUSVAULT at sign-up. It activates rakeback on your account and lets you request Stake's 200% first deposit bonus. See the full <a href="../stake/">Stake promo code guide</a>.</p>
{box("stake")}""",
 faq=[("How is the Stake weekly bonus calculated?","Stake says it's based on your wagering over the previous 7 days plus a base amount tied to your VIP level. The exact formula isn't published."),
      ("When is the Stake weekly bonus paid?","Every Saturday at 12:30 GMT, in Stake's VIP-only Telegram group."),
      ("What VIP level do I need for the Stake weekly bonus?","Bronze or higher. Bronze is reached after $10,000 in total wagers."),
      ("Is this Stake weekly bonus calculator accurate?","It's an estimate. Add one weekly boost you've already received to get an estimate based on your own account instead of a rough range.")])
OG["stake-weekly-bonus-calculator"] = "stake"

GUIDES["stake-promo-code-existing-users"] = dict(
 title="Stake Promo Code for Existing Users ({{MONTH}}) – What Actually Works",
 desc="Is there a Stake promo code for existing users? The honest answer: welcome codes are for new accounts only. Here's what existing players can claim – bonus drops, VIP boosts, reloads and races.",
 h1="Stake promo code for <em>existing users</em>", crumb="Stake promo code for existing users",
 lead="Short answer: there's no promo code that gives an existing Stake account the welcome bonus. Pages promising one are wrong. But existing players do have codes and rewards – here's what really exists and how to claim it.",
 body=CMP_CSS + f"""<h2>Welcome codes are for new accounts only</h2>
<p>A welcome or referral code like BONUSVAULT can only be added when you sign up, or under Account › Settings › Offers within 24 hours of creating your account (<a href="{_HELP_WELCOME}" target="_blank" rel="noopener">Stake help center</a>). After that the field closes. If you signed up with a code but something didn't apply, Stake asks you to contact live chat.</p>
<h2>What existing players can claim</h2>
<table class="cmp">{trow(["Reward","Code needed?","Who gets it"],head=True)}{trow(["Bonus drops","Yes – a drop code","Active players who meet the drop's wagering requirement"])}{trow(["Weekly boost","No","Bronze VIP and up"])}{trow(["Monthly bonus","No","Bronze VIP and up, paid by email"])}{trow(["Level-up bonus","No","Everyone who reaches a new VIP level"])}{trow(["Rakeback","No","Bronze VIP and up, or from day one with a welcome code"])}{trow(["Reload","No","Platinum VIP and up"])}{trow(["Daily race &amp; weekly raffle","No","Anyone who plays during the period"])}</table>
<h2>Stake bonus drops – the only real "existing user" codes</h2>
<p>Bonus drops are short codes Stake releases on its own channels, such as its official X account, Telegram, forum and streams. They're usually limited in number and gone within minutes.</p>
<ul class="list">
<li><b>Where to redeem:</b> Account › Settings › Offers › Redeem Bonus Drop. You can also type <code>/drop</code> followed by the code in Stake's chat.</li>
<li><b>Requirements:</b> most drops need a minimum amount wagered in the past 7 days. If you see "you have not met the weekly wagering requirement", that's why.</li>
<li><b>Watch out:</b> only trust codes from Stake's official accounts. Fake "drop code" sites and DMs are a common scam – Stake never asks for your password or a deposit to release a drop.</li>
</ul>
<h2>VIP rewards (no code needed)</h2>
<p>Most value for existing players comes from Stake's VIP program, which starts at Bronze after $10,000 in total wagers. You'll get rakeback, a weekly boost every Saturday and a monthly bonus around the 15th. Estimate yours with our <a href="../stake-weekly-bonus-calculator/">Stake weekly bonus calculator</a>.</p>
<div class="note"><b>Opening a second account to get the welcome bonus again breaks Stake's terms</b> and can get both accounts closed and winnings withheld.</div>
<h2>New to Stake?</h2>
<p>If you don't have an account yet, use code BONUSVAULT when you sign up. Here's <a href="../where-to-enter-stake-promo-code/">where to enter the Stake promo code</a>.</p>
{box("stake")}""",
 faq=[("Is there a Stake promo code for existing users?","Not for the welcome bonus – that's for new accounts only. Existing players can redeem bonus drop codes and get VIP rewards like the weekly boost without a code."),
      ("Can I add a Stake promo code after signing up?","Only within 24 hours of creating your account, under Account › Settings › Offers. After that it's no longer possible."),
      ("Where do I find Stake bonus drop codes?","On Stake's official channels, such as its X account, Telegram, forum and streams. Drops are limited and often need a minimum amount wagered in the past 7 days."),
      ("How do I redeem a Stake bonus drop?","Go to Account › Settings › Offers › Redeem Bonus Drop and enter the code, or type /drop and the code in Stake's chat.")])
OG["stake-promo-code-existing-users"] = "stake"

GUIDES["where-to-enter-stake-promo-code"] = dict(
 title="Where to Enter the Stake Promo Code ({{MONTH}}) – Step by Step",
 desc="Where to enter a Stake promo code: in the code field at sign-up, or under Account › Settings › Offers within 24 hours. Plus how to claim the 200% bonus and fix a code that didn't work.",
 h1="Where to enter the <em>Stake promo code</em>", crumb="Where to enter the Stake promo code",
 lead="There are two places to enter a Stake promo code – and a 24-hour deadline. Here's exactly where to type BONUSVAULT, how the 200% bonus is then added, and what to do if it didn't work.",
 body=f"""<h2>Option 1: when you sign up</h2>
<ol class="list">
<li>Open Stake through the <b>Claim Stake bonus</b> button on this page – the code BONUSVAULT is added automatically.</li>
<li>Fill in email, username, password and date of birth.</li>
<li>Check the <b>Code (optional)</b> field. If it's empty, type <b>BONUSVAULT</b>.</li>
<li>Finish the registration.</li>
</ol>
<h2>Option 2: within 24 hours, under Offers</h2>
<p>Forgot the code? You have 24 hours from creating your account:</p>
<ol class="list">
<li>Log in and open <b>Account › Settings</b>.</li>
<li>Go to the <b>Offers</b> tab.</li>
<li>Enter <b>BONUSVAULT</b> in the welcome offer field and press <b>Submit</b>.</li>
</ol>
<p>After 24 hours this field closes and the code can no longer be added (<a href="{_HELP_WELCOME}" target="_blank" rel="noopener">Stake help center</a>).</p>
<h2>Then: claim the 200% deposit bonus</h2>
<p>Entering the code activates rakeback on your account. The 200% first deposit bonus itself is added by Stake's support:</p>
<ol class="list">
<li>Make your first deposit (from $10).</li>
<li>Open live chat and ask for the welcome bonus – say whether you want the casino or sports version.</li>
<li>Stake asks for KYC level 2 before adding the bonus.</li>
</ol>
<p>The bonus has 40x wagering on your deposit plus the bonus, and each bet counts only up to 1% of your deposit – see <a href="../stake-welcome-bonus-explained/">Stake welcome bonus explained</a>. Our <a href="../wagering-calculator/">wagering calculator</a> shows what that means for your deposit.</p>
<h2>Code didn't work?</h2>
<ul class="list">
<li><b>More than 24 hours since sign-up:</b> the code can't be added anymore. Contact live chat if you entered it at sign-up and it didn't apply.</li>
<li><b>Typo or space:</b> enter BONUSVAULT without spaces.</li>
<li><b>Bonus drop code instead of a welcome code:</b> drop codes go in the separate Redeem Bonus Drop box – see <a href="../stake-promo-code-existing-users/">Stake codes for existing users</a>.</li>
<li><b>Restricted country:</b> Stake doesn't accept players from many countries. Using a VPN breaks its terms.</li>
</ul>
{box("stake")}""",
 faq=[("Where do I enter a Stake promo code?","In the Code (optional) field when you sign up, or under Account › Settings › Offers within 24 hours of creating your account."),
      ("Can I enter the Stake promo code later?","Only within 24 hours of sign-up. After that the code can't be added."),
      ("Does the promo code give the 200% bonus automatically?","The code activates rakeback. The 200% first deposit bonus is added by Stake's live support after your first deposit."),
      ("Where do I enter a Stake bonus drop code?","In the Redeem Bonus Drop box under Account › Settings › Offers, or by typing /drop and the code in Stake's chat.")])
OG["where-to-enter-stake-promo-code"] = "stake"

EXTRA_TITLES["stake-weekly-bonus-calculator"] = "Stake weekly bonus calculator"
EXTRA_TITLES["stake-promo-code-existing-users"] = "Stake codes for existing users"
EXTRA_TITLES["where-to-enter-stake-promo-code"] = "Where to enter the Stake code"
for _s in ["stake-weekly-bonus-calculator", "stake-promo-code-existing-users", "where-to-enter-stake-promo-code"]:
    EXTRA_NEEDS[_s] = "stake"
