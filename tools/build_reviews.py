import json, os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scores import CRITERIA, SCORES, NOTES, total

OUT = sys.argv[1]  # path to public/

CSS = r"""
:root{--paper:#EEF1EA;--paper2:#E3E8DF;--ink:#17213A;--muted:#566079;--line:#C9D0C4;--ticket:#FFD84D;--ticket-edge:#E9BE2C;--stamp:#C7362C;--white:#FBFCF8;
--bg:var(--paper);--panel:var(--white);--panel2:var(--paper2);--text:var(--ink);--gold:var(--ink);--gold2:var(--ink);--green:#1E7A4F;--red:var(--stamp)}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
body{background:var(--paper);color:var(--ink);font:400 16.5px/1.65 "Public Sans",system-ui,sans-serif}
a{color:var(--ink)}
:focus-visible{outline:3px solid var(--stamp);outline-offset:2px}
.wrap{max-width:820px;margin:0 auto;padding:0 22px}
.wide{max-width:1080px}
.notice{background:var(--ink);color:#DDE3EE;font-size:13px;text-align:center;padding:7px 16px}
.notice b{color:var(--ticket)}
header{border-bottom:2px solid var(--ink)}
.bar{display:flex;align-items:center;justify-content:space-between;height:66px;gap:20px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:26px}
.logo span{color:inherit}
nav{display:flex;gap:20px;font-size:14.5px;font-weight:600}
nav a{text-decoration:none}
nav a:hover,nav a.on{text-decoration:underline;text-underline-offset:4px}
.crumbs{font-size:13.5px;color:var(--muted);padding:24px 0 0}
.crumbs a{color:var(--muted)}
h1{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:clamp(40px,6vw,64px);line-height:.95;margin:14px 0 16px}
h1 em{font-style:normal}
.lead{font-size:18px;color:#2C3754}
.updated{color:var(--muted);font-size:13px;margin-top:10px}
.byline{display:flex;flex-wrap:wrap;gap:6px 16px;color:var(--muted);font-size:13.5px;margin-top:12px}
.byline a{color:var(--muted)}
h2{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:36px;line-height:1.05;margin:46px 0 12px}
h3{font-size:17px;margin:20px 0 6px}
p{margin:10px 0;color:#2C3754}
ul.list,ol.list{margin:10px 0 10px 22px;color:#2C3754}
ul.list li,ol.list li{margin:6px 0}

/* offer ticket */
.box{display:grid;grid-template-columns:1fr 280px;background:var(--white);border:2px solid var(--ink);border-radius:8px;margin:28px 0}
.box > div:first-child{padding:22px 24px}
.box .label{color:var(--muted)!important;text-transform:none!important;letter-spacing:0!important;font-size:14px!important}
.big{font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:68px;line-height:.85;letter-spacing:-1px;color:var(--ink)}
.big small{font-size:24px;letter-spacing:0;margin-left:4px}
.offer-l{font-size:17px;font-weight:700;margin-top:8px}
.terms{font-size:13px;color:var(--muted);margin-top:6px}
.cta{background:var(--ticket);border-left:2px dashed var(--ink);border-radius:0 6px 6px 0;padding:20px;display:flex;flex-direction:column;justify-content:center;gap:10px;position:relative}
.cta::before,.cta::after{content:"";position:absolute;left:-12px;width:22px;height:22px;border-radius:50%;background:var(--paper);border:2px solid var(--ink)}
.cta::before{top:-12px;clip-path:inset(50% 0 0 0)}
.cta::after{bottom:-12px;clip-path:inset(0 0 50% 0)}
.cta > a:not(.btn){text-align:center;font-size:13.5px;font-weight:600}
.code{display:flex;align-items:center;justify-content:space-between;gap:8px;background:var(--white);border:2px solid var(--ink);border-radius:6px;padding:8px 10px;font-size:12.5px;color:var(--muted)}
.code b{font-family:"Courier Prime",monospace;font-weight:700;font-size:16px;letter-spacing:.5px;color:var(--ink);margin-left:2px}
.copy{background:none;border:none;color:var(--ink);cursor:pointer;font:700 12.5px "Public Sans",sans-serif;text-decoration:underline;text-underline-offset:3px;padding:2px}
.btn{display:block;text-align:center;background:var(--ink);color:var(--white)!important;font-weight:700;text-decoration:none;padding:12px 16px;border-radius:6px;font-size:15px}
.btn:hover{background:#24304F}

table{width:100%;border-collapse:separate;border-spacing:0;font-size:15px;margin:12px 0;background:var(--white);border:2px solid var(--ink);border-radius:8px;overflow:hidden}
th,td{padding:11px 14px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
th{width:38%;color:var(--muted);font-weight:600;background:var(--paper2)}
tr:last-child td,tr:last-child th{border-bottom:none}
.pc{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:12px 0}
.pc div{background:var(--white);border:2px solid var(--ink);border-radius:8px;padding:16px 20px}
.pc h3{margin:0 0 6px;font-size:16px}
.pc .pro h3{color:var(--green)}
.pc .con h3{color:var(--stamp)}
.pc ul{margin-left:18px;color:#2C3754;font-size:15px}
.pc li{margin:5px 0}
.note{background:var(--white);border:2px solid var(--ink);border-left-width:8px;border-radius:8px;padding:14px 18px;color:#2C3754;font-size:15px;margin:16px 0}
.note b{color:var(--ink)}
details{border-bottom:1px solid var(--line);padding:14px 0}
summary{cursor:pointer;font-weight:700;list-style:none;display:flex;justify-content:space-between;gap:16px}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:26px;line-height:.8}
details[open] summary::after{content:"\2013"}
details p{color:var(--muted);font-size:15px}
.others{display:grid;grid-template-columns:repeat(3,1fr);gap:0 26px;margin:14px 0;border-top:1px solid var(--line)}
.others a{display:block;border-bottom:1px solid var(--line);padding:12px 0;text-decoration:none}
.others a:hover b{text-decoration:underline;text-underline-offset:4px}
.others b{display:block;font-size:15.5px}
.others span{color:var(--muted);font-size:13.5px}

.toc{border-top:2px solid var(--ink);border-bottom:2px solid var(--ink);padding:14px 0;margin:24px 0}
.toc b{font-size:14px;color:var(--muted);font-weight:600}
.toc ol{margin:8px 0 0 20px;columns:2;column-gap:28px;font-size:15px}
.toc li{margin:4px 0}
.toc a{text-decoration:none}
.toc a:hover{text-decoration:underline}
.scorebox{display:grid;grid-template-columns:150px 1fr;gap:22px;align-items:center;background:var(--white);border:2px solid var(--ink);border-radius:8px;padding:20px 22px;margin:14px 0}
.scorebig{text-align:center}
.scorebig b{display:block;font-family:"Big Shoulders Display",sans-serif;font-weight:900;font-size:64px;line-height:.9}
.scorebig span{font-size:12.5px;color:var(--muted)}
.bars{display:grid;gap:9px}
.sbar{display:grid;grid-template-columns:150px 1fr 30px;gap:10px;align-items:center;font-size:14px}
.sbar i{display:block;height:10px;border-radius:99px;background:var(--paper2);border:1px solid var(--line);overflow:hidden}
.sbar i::before{content:"";display:block;height:100%;width:var(--w);background:var(--ink)}
.sbar em{font-style:normal;text-align:right;font-weight:700}
.sticky{position:fixed;left:0;right:0;bottom:0;z-index:40;display:none;align-items:center;justify-content:space-between;gap:12px;background:var(--ticket);border-top:2px dashed var(--ink);padding:10px 14px}
.sticky div{font-size:13px;color:#3B3510}
.sticky div b{display:block;color:var(--ink);font-size:14px}
.sticky .btn{padding:10px 16px;font-size:14px}
.byline + .box{margin-top:22px}
footer{border-top:2px solid var(--ink);margin-top:60px;padding:30px 0 50px;color:var(--muted);font-size:13.5px}
footer p{color:var(--muted);font-size:13.5px;max-width:52em}
.flinks{display:flex;flex-wrap:wrap;gap:8px 20px;margin-bottom:12px}
.flinks a{color:var(--ink);text-decoration:none;font-weight:600}
.flinks a:hover{text-decoration:underline}
.toast{position:fixed;bottom:22px;left:50%;transform:translate(-50%,120px);background:var(--ink);color:var(--white);font-weight:700;padding:11px 18px;border-radius:6px;transition:transform .25s;z-index:50}
.toast.show{transform:translate(-50%,0)}
@media(max-width:760px){
 .box{grid-template-columns:1fr}
 .cta{border-left:none;border-top:2px dashed var(--ink);border-radius:0 0 6px 6px}
 .cta::before,.cta::after{top:-12px;bottom:auto}
 .cta::before{left:-12px;clip-path:inset(0 0 0 50%)}
 .cta::after{left:auto;right:-12px;clip-path:inset(0 50% 0 0)}
 .pc{grid-template-columns:1fr}.others{grid-template-columns:1fr}
 nav a:not(.home){display:none}th{width:42%}
 .sticky{display:flex}body{padding-bottom:70px}.toc ol{columns:1}.scorebox{grid-template-columns:1fr}.sbar{grid-template-columns:120px 1fr 26px}
}
"""

LOGO_SVG = '<svg width="34" height="24" viewBox="0 0 34 24" aria-hidden="true"><path d="M2 2h30v6a4 4 0 0 0 0 8v6H2v-6a4 4 0 0 0 0-8z" fill="#FFD84D" stroke="#17213A" stroke-width="2.2" stroke-linejoin="round"/><path d="M23 4v16" stroke="#17213A" stroke-width="2" stroke-dasharray="2.5 2.5"/></svg>'

CASINOS = [
 dict(
  slug="stake", name="Stake", code="BONUSVAULT", copy="BONUSVAULT",
  url="/go/stake",
  title="Stake Promo Code BONUSVAULT ({{MONTH}}) – 200% Welcome Bonus",
  desc="Use Stake promo code BONUSVAULT to unlock a 200% first deposit bonus. How to claim it, wagering terms, KYC rules, licence and FAQ – updated {{MONTH}}.",
  h1='Stake Promo Code: <em>BONUSVAULT</em>',
  lead="Enter the Stake promo code <b>BONUSVAULT</b> when you register to unlock Stake's 200% first deposit bonus. Below you'll find exactly how to claim it, what the wagering terms mean and what to know about KYC before you deposit.",
  big='200%', offer="First deposit bonus", terms="New accounts. From $10. 40× on deposit + bonus. KYC level 2 first. 18+.",
  facts=[("Promo code","BONUSVAULT"),("Welcome offer","200% first deposit bonus"),("Wagering","40x on deposit + bonus"),("Max bet while wagering","1% of deposit"),("Minimum deposit","$10"),("Products","Casino, live casino, sportsbook"),("Licence","Curaçao (OGL/2024/1451/0918)"),("KYC","Level-based verification")],
  about=["Stake is one of the largest crypto casinos and sportsbooks in the world. It combines thousands of slots and live dealer tables with a full sportsbook covering football, tennis, basketball, esports and much more, all under one account.",
         "The site is built around crypto payments, with Bitcoin, Ethereum, USDT, Litecoin and many other coins supported for deposits and withdrawals. Stake operates under a Curaçao gaming licence."],
  claim=["Click <b>Claim bonus</b> on this page – the code BONUSVAULT is added automatically.","Create your account. If the code field is empty, type <b>BONUSVAULT</b> in the code field. Forgot? You can still add it under Account › Settings › Offers within 24 hours of signing up.","Make your first deposit of at least $10 in crypto.","Ask Stake's live support to add the 200% welcome bonus and say whether you want the casino or sports version. Support may ask you to verify your identity first. Already have an account? See <a href=\"/stake-promo-code-existing-users/\">what existing players can claim</a>."],
  bonus=["The welcome bonus doubles your first deposit with a 200% match. The 40x wagering requirement applies to your deposit plus the bonus: a $50 deposit gives $100 in bonus funds, so you need to place 40 × $150 = $6,000 in qualifying bets before cashing out. While wagering, each bet counts only up to 1% of your deposit, and some games don't count. Stake asks for KYC level 2 before adding the bonus. Full breakdown: <a href=\"/stake-welcome-bonus-explained/\">Stake welcome bonus explained</a>.",
         "Enter the code when you create your account, or add it under Account › Settings › Offers within 24 hours – after that it can no longer be added. The 200% match itself is added by Stake's live support after your first deposit. The exact maximum bonus can vary by region – the figure Stake confirms is the one that applies. See <a href=\"/where-to-enter-stake-promo-code/\">where to enter the Stake promo code</a> for step-by-step help."],
  pros=["Huge sportsbook and casino in one account","Supports 20+ cryptocurrencies","Large welcome match (200%)","Regular promotions and VIP rewards"],
  cons=["40x wagering on deposit + bonus","Not available in many countries","Code must be added within 24 hours of sign-up"],
  kyc="Stake uses level-based verification. You can usually start playing with basic details, but higher verification levels (ID and proof of address) can be required for larger withdrawals or when requested by the site.",
  restricted="Stake does not accept players from a long list of countries, including the US, UK, Australia, France, Germany, Italy, Spain, the Netherlands and Sweden, as well as Ontario and Alberta in Canada. In Mexico, Colombia, Peru and Brazil Stake runs separate locally licensed sites. Check the restricted territories in Stake's terms before signing up.",
  faq=[("What is the Stake promo code?","The Stake promo code is BONUSVAULT. Use it when creating your account to unlock the 200% first deposit welcome bonus."),
       ("Can I add the Stake promo code after registering?","Yes, but only within 24 hours of creating your account: go to Account › Settings › Offers, enter BONUSVAULT and press Submit. After 24 hours the code can no longer be added."),
       ("What is the wagering requirement on the Stake bonus?","40x on your deposit plus the bonus – 120 times your deposit in total. A $100 deposit means $12,000 in qualifying bets, with each bet counting only up to 1% of your deposit."),
       ("Does Stake require KYC?","Stake uses level-based KYC. Basic play is possible with minimal details, but level 2 verification is required before the welcome bonus is added, and higher levels can be needed for larger withdrawals."),
       ("Is there a Stake promo code for existing users?","Not for the welcome bonus – it's for new accounts only. Existing players can redeem bonus drop codes and get VIP rewards. See <a href=\"/stake-promo-code-existing-users/\">Stake codes for existing users</a>."),
       ("How much is the Stake weekly bonus?","It depends on your wagering over the last 7 days and your VIP level, from Bronze. Estimate it with our <a href=\"/stake-weekly-bonus-calculator/\">Stake weekly bonus calculator</a>."),
       ("Is Stake available in my country?","Stake blocks players from many countries. Check the restricted territories list in Stake's terms before signing up.")],
 ),
 dict(
  slug="shuffle", name="Shuffle", code="BONUSVAULT", copy="BONUSVAULT",
  url="/go/shuffle",
  title="Shuffle Referral Code BONUSVAULT ({{MONTH}}) – 200% Deposit Bonus",
  desc="Shuffle referral code BONUSVAULT unlocks a 200% first deposit match. Minimum deposit, 40x wagering, KYC steps and FAQ explained – updated {{MONTH}}.",
  h1='Shuffle Referral Code: <em>BONUSVAULT</em>',
  lead="Sign up with the Shuffle referral code <b>BONUSVAULT</b> to claim a 200% match on your first deposit. Here's how the offer works, the terms that matter, and what verification you'll need to complete first.",
  big='200%', offer="First deposit match", terms="New accounts. From $100. 40× on deposit + bonus. KYC level 1 first. 18+.",
  facts=[("Referral code","BONUSVAULT"),("Welcome offer","200% first deposit match"),("Minimum deposit","$100"),("Wagering","40x deposit + bonus"),("Products","Casino, live casino, sportsbook"),("Operator","Natural Nine B.V."),("Licence","Curaçao (OGL/2024/1337/0628)"),("KYC","Level 1 required before bonus")],
  about=["Shuffle is a crypto-first casino and sportsbook known for fast crypto payments and a clean, modern site. It offers slots, live dealer games and in-house originals alongside a sportsbook with a wide range of markets.",
         "Shuffle is operated by Natural Nine B.V. and licensed in Curaçao. Deposits and withdrawals are made mainly in cryptocurrencies."],
  claim=["Click <b>Claim bonus</b> on this page – the code BONUSVAULT is attached automatically.","Register your account and complete KYC level 1 verification.","Make a first deposit of at least $100.","Before your first bet, ask Shuffle's live support to add the 200% bonus and confirm. Step-by-step: <a href=\"/how-to-claim-shuffle-bonus/\">how to claim the Shuffle bonus</a>."],
  bonus=["The welcome offer is a 200% match on your first deposit, with a minimum qualifying deposit of $100. The wagering requirement is 40x and is calculated on the deposit plus the bonus combined, so it's important to read the terms before you deposit.",
         "Shuffle requires KYC level 1 to be completed before the bonus is applied. The maximum bonus can vary – the figure shown on Shuffle's own sign-up page always applies."],
  pros=["High 200% deposit match","Fast crypto payments","Sportsbook and casino in one account","Curaçao licence with a named operator"],
  cons=["$100 minimum deposit for the bonus","40x wagering on deposit + bonus","Verification required before bonus"],
  kyc="Shuffle requires KYC level 1 before the welcome bonus is applied. Additional verification can be requested later, for example before larger withdrawals.",
  restricted="Shuffle's terms list restricted territories including the US, UK, Australia, Germany, the Netherlands, Portugal, Spain, Singapore and Sweden. VPN use is not allowed. Always check the current list in Shuffle's terms.",
  faq=[("What is the Shuffle referral code?","The Shuffle referral code is BONUSVAULT. Register through our link and the code is applied automatically."),
       ("What is the minimum deposit for the Shuffle bonus?","You need to deposit at least $100 to qualify for the 200% welcome match."),
       ("What is the wagering requirement at Shuffle?","The welcome offer has a 40x wagering requirement on the deposit plus bonus combined."),
       ("Do I need to verify my account for the Shuffle bonus?","Yes. KYC level 1 must be completed before the bonus is applied."),
       ("Can I use a VPN on Shuffle?","No. Shuffle's terms prohibit VPN use, and accounts from restricted countries can be closed.")],
 ),
 dict(
  slug="gamdom", name="Gamdom", code="dreambig", copy="dreambig",
  url="/go/gamdom",
  title="Gamdom Promo Code DREAMBIG ({{MONTH}}) – 15% Instant Rakeback",
  desc="Gamdom promo code DREAMBIG gives new players 15% instant rakeback for 7 days with no wagering. How to claim, terms, KYC and FAQ – updated {{MONTH}}.",
  h1='Gamdom Promo Code: <em>DREAMBIG</em>',
  lead="Join Gamdom with the promo code <b>DREAMBIG</b> and get 15% instant rakeback on your bets for your first 7 days – with no wagering requirement. Here's how it works and how to make the most of it.",
  big='15% <small>rakeback</small>', offer="Instant rakeback for 7 days", terms="New accounts. 15% rakeback for 7 days. No wagering. 18+.",
  facts=[("Promo code","DREAMBIG"),("Welcome offer","15% instant rakeback for 7 days"),("Wagering","None on rakeback"),("Products","Casino, sportsbook, esports"),("Founded","2016"),("Licence","Anjouan"),("KYC","On request")],
  about=["Gamdom has been running since 2016 and is especially popular with esports and CS2 fans. Alongside the casino it offers a sportsbook with both traditional sports and a strong esports selection.",
         "Instead of a classic deposit match, Gamdom's welcome offer gives you a share of the house edge back on every bet you place. Gamdom operates under an Anjouan licence."],
  claim=["Click <b>Claim bonus</b> on this page – the code DREAMBIG is applied automatically.","Create your account and verify your email.","Activate the welcome offer on the promotions page shortly after signing up – it has a short claim window.","Deposit and play. Rakeback is credited instantly as you bet for 7 days."],
  bonus=["Rakeback returns a percentage of the house edge on every bet you place, whether you win or lose. With 15% instant rakeback for your first 7 days, the more you play in that week, the more you get back.",
         "The big advantage is that there's no wagering requirement on the rakeback, so it can be withdrawn straight away. Make sure to activate the offer soon after creating your account, as the claim window is short."],
  pros=["No wagering on the rakeback","Strong esports and CS2 selection","Running since 2016","Simple, transparent welcome offer"],
  cons=["No traditional deposit match","Offer only lasts 7 days","Anjouan licence has lighter oversight"],
  kyc="Gamdom doesn't require full KYC up front, but can ask for identity verification at any time – typically before withdrawals or if account activity needs to be checked.",
  restricted="Gamdom blocks players from a number of countries, including the US, UK, Australia, France, Germany, Spain, the Netherlands, Denmark and Sweden. Check Gamdom's terms for the full list.",
  faq=[("What is the Gamdom promo code?","The Gamdom promo code is DREAMBIG. It gives new players 15% instant rakeback for their first 7 days."),
       ("Does the Gamdom rakeback have wagering?","No. The rakeback has no wagering requirement and can be withdrawn directly."),
       ("Does Gamdom have a deposit bonus?","Gamdom's main welcome offer is rakeback rather than a classic deposit match. Offers can vary by region."),
       ("Does Gamdom require KYC?","Not up front, but Gamdom can request verification at any time, for example before withdrawals."),
       ("Is Gamdom good for esports betting?","Yes. Gamdom is known for its esports and CS2 betting markets alongside regular sports.")],
 ),
 dict(
  slug="roobet", name="Roobet", code="vaulrbonus", copy="vaulrbonus",
  url="/go/roobet",
  title="Roobet Promo Code ({{MONTH}}): VAULRBONUS – 20% Cashback, No Wagering",
  desc="Roobet promo code VAULRBONUS gives new players 20% cashback for 7 days with no wagering. Plus: is there a Roobet no deposit code or a code for existing users? Honest answers and FAQ.",
  h1='Roobet Promo Code: <em>VAULRBONUS</em>',
  lead="Sign up at Roobet with the promo code <b>VAULRBONUS</b> and collect 20% cashback during your first 7 days. Below: how to claim it, the limits, and what else Roobet offers new players.",
  big='20% <small>cashback</small>', offer="Cashback on your first 7 days", terms="New accounts. From $5. Max $200/day, $1,400 total. No wagering. 18+.",
  facts=[("Promo code","VAULRBONUS"),("Welcome offer","20% cashback for 7 days"),("Limits","Up to $200 per day, $1,400 total"),("Minimum deposit","$5"),("Wagering","None on cashback"),("Products","Casino, sportsbook"),("Launched","2019"),("Licence","Curaçao")],
  about=["Roobet launched in 2019 and has grown into one of the best-known crypto casinos, with thousands of slots, live casino games, in-house originals and a sportsbook.",
         "Beyond the welcome offer, Roobet runs regular weekly raffles and a RooWards program that gives rakeback-style rewards based on how much you play."],
  claim=["Click <b>Claim bonus</b> on this page – the code VAULRBONUS is added automatically.","Register your Roobet account.","Make your first deposit (from $5).","Play during your first 7 days and collect your daily cashback."],
  bonus=["Roobet's welcome offer gives you 20% cashback during your first seven days. Cashback is capped at $200 per day and $1,400 in total, and comes without a wagering requirement, so you can withdraw it or keep playing.",
         "The exact welcome offer can vary by region. The offer shown on Roobet's own site when you register always applies."],
  pros=["No wagering on cashback","Low $5 minimum deposit","Weekly raffles and RooWards rewards","Casino and sportsbook in one"],
  cons=["Cashback capped per day and in total","No classic deposit match","Restricted in many countries"],
  kyc="Roobet can request identity verification, for example before withdrawals or to confirm eligibility for promotions.",
  restricted="Roobet restricts players from countries including the US, UK, Australia, Germany, the Netherlands, Spain, Portugal, Poland and Sweden. Using a VPN to access Roobet from a restricted country can lead to account closure. Check Roobet's terms for the full list.",
  faq=[("What is the Roobet promo code?","The Roobet promo code is VAULRBONUS. Use it at sign-up to claim the welcome cashback offer."),
       ("How does the Roobet welcome bonus work?","New players get 20% cashback during their first 7 days, up to $200 per day and $1,400 in total."),
       ("Is there wagering on Roobet cashback?","No. The welcome cashback comes without a wagering requirement."),
       ("What is the minimum deposit at Roobet?","The welcome cashback can be activated with a deposit from $5."),
       ("Does Roobet require KYC?","Roobet can ask for verification, typically before withdrawals or to confirm eligibility for promotions."),
       ("Is there a Roobet no deposit promo code?","Roobet's welcome offer is cashback on what you play during your first 7 days, so it needs a deposit. Be careful with sites promising a no-deposit code – Roobet doesn't run one as a standard offer."),
       ("Is there a Roobet promo code for existing users?","No. Welcome codes like VAULRBONUS are for new accounts. Existing players are rewarded through RooWards, weekly raffles and Roobet's own promotions.")],
 ),
]

def page(c):
    others = [o for o in CASINOS if o["slug"] != c["slug"]]
    facts = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in c["facts"])
    about = "".join(f"<p>{p}</p>" for p in c["about"])
    claim = "".join(f"<li>{s}</li>" for s in c["claim"])
    bonus = "".join(f"<p>{p}</p>" for p in c["bonus"])
    pros = "".join(f"<li>{s}</li>" for s in c["pros"])
    cons = "".join(f"<li>{s}</li>" for s in c["cons"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in c["faq"])
    oth = "".join(f'<a data-casino="{o["slug"]}" href="/{o["slug"]}/"><b>{o["name"]}</b><span>Code {o["code"]}</span></a>' for o in others)
    navl = "".join(f'<a data-casino="{o["slug"]}" href="/{o["slug"]}/"{" class=on" if o["slug"]==c["slug"] else ""}>{o["name"]}</a>' for o in CASINOS)
    schema = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in c["faq"]]}
    crumbs = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"BonusVault","item":"https://bonusvaultcodes.com/"},{"@type":"ListItem","position":2,"name":f'{c["name"]} promo code',"item":f'https://bonusvaultcodes.com/{c["slug"]}/'}]}
    n = c["name"]
    sc = SCORES[c["slug"]]
    bars = "".join(f'<div class="sbar"><span>{label}</span><i style="--w:{sc[k]*10}%"></i><em>{sc[k]}</em></div>' for k, label, w, _ in CRITERIA)
    scorebox = f'<div class="scorebox"><div class="scorebig"><b>{total(c["slug"])}</b><span>BonusVault score / 10</span></div><div><div class="bars">{bars}</div><p class="terms" style="margin-top:10px">{NOTES[c["slug"]]} <a href="../how-we-rate/">How we rate</a></p></div></div>'
    toc_items = [("glance", f"{n} bonus at a glance"), ("score", "BonusVault score"), ("claim", "How to claim"), ("terms", "Bonus terms explained"), ("about", f"About {n}"), ("proscons", "Pros and cons"), ("kyc", "KYC and verification"), ("countries", "Available countries"), ("faq", "FAQ")]
    toc = '<div class="toc"><b>On this page</b><ol>' + "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in toc_items) + '</ol></div>'
    sticky = f'<div class="sticky"><div><b>{n}: {c["offer"]}</b>Code {c["code"]}</div><a class="btn go-copy" href="{c["url"]}" data-code="{c["copy"]}" data-name="{n}" target="_blank" rel="sponsored nofollow noopener">Copy code &amp; go</a></div>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{c["title"]}</title>
<meta name="description" content="{html.escape(html.unescape(c["desc"]))}">
<meta property="og:title" content="{html.escape(html.unescape(c["title"]))}">
<meta property="og:description" content="{html.escape(html.unescape(c["desc"]))}">
<meta property="og:type" content="article">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;800;900&family=Courier+Prime:wght@700&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/review.css">
<script type="application/ld+json">{json.dumps(schema)}</script>
<script type="application/ld+json">{json.dumps(crumbs)}</script>
</head>
<body>
<div class="notice"><b>18+ only.</b> Not intended for users in countries where online gambling is prohibited or where {n} does not accept players. Gamble responsibly.</div>
<header><div class="wrap wide bar">
<a class="logo" href="/">{LOGO_SVG}BonusVault</a>
<nav><a class="home" href="/">All offers</a>{navl}</nav>
</div></header>

<main class="wrap">
<div class="crumbs"><a href="/">BonusVault</a> › {n} promo code</div>
<h1>{c["h1"]}</h1>
<p class="lead">{c["lead"]}</p>
<div class="byline"><span>By the <a href="/about/">BonusVault editorial team</a></span><span>Updated {{UPDATED}}</span><span><a href="/how-we-rate/">How we rate</a></span></div>

<div class="box">
  <div>
    <div class="big">{c["big"]}</div>
    <div class="offer-l">{c["offer"]}</div>
    <div class="terms">{c["terms"]}</div>
  </div>
  <div class="cta">
    <div class="code">Code <b>{c["code"]}</b><button class="copy" data-code="{c["copy"]}">COPY</button></div>
    <a class="btn go-copy" href="{c["url"]}" data-code="{c["copy"]}" data-name="{n}" target="_blank" rel="sponsored nofollow noopener">Copy code &amp; go to {n}</a>
  </div>
</div>

{toc}
<h2 id="glance">{n} bonus at a glance</h2>
<table>{facts}</table>

<h2 id="score">BonusVault score</h2>
{scorebox}

<h2 id="claim">How to claim the {n} welcome offer</h2>
<ol class="list">{claim}</ol>

<h2 id="terms">{n} bonus terms explained</h2>
{bonus}

<h2 id="about">About {n}</h2>
{about}

<h2 id="proscons">{n} pros and cons</h2>
<div class="pc"><div class="pro"><h3>Pros</h3><ul>{pros}</ul></div><div class="con"><h3>Cons</h3><ul>{cons}</ul></div></div>

<h2 id="kyc">KYC and verification at {n}</h2>
<p>{c["kyc"]}</p>

<h2 id="countries">Is {n} available in my country?</h2>
<div class="note"><b>Restricted countries:</b> {c["restricted"]}</div>

<h2 id="faq">{n} promo code FAQ</h2>
{faq}

<h2>Compare other crypto casino codes</h2>
<div class="others">{oth}</div>

<div class="note" style="margin-top:34px"><b>Gamble responsibly.</b> Gambling should be entertainment, not a way to make money. Set a budget and use deposit limits. Need help? Visit <a href="https://www.begambleaware.org" target="_blank" rel="noopener">BeGambleAware.org</a> or <a href="https://www.gamblersanonymous.org" target="_blank" rel="noopener">Gamblers Anonymous</a>.</div>
</main>

<footer><div class="wrap">
<div class="flinks"><a href="/about/">About BonusVault</a><a href="/how-we-rate/">How we rate</a><a href="/affiliate-disclosure/">Affiliate disclosure</a><a href="/privacy-policy/">Privacy policy</a><a href="/contact/">Contact</a><a href="/responsible-gambling/">Responsible gambling</a></div>
<p><b style="color:var(--text)">Affiliate disclosure:</b> BonusVault may earn a commission when you sign up through our links, at no extra cost to you. BonusVault is an independent comparison site and does not offer gambling services. Content is intended only for adults in jurisdictions where online gambling is legal and where the listed operators accept players. Bonus terms are set by each operator and can change at any time.</p>
<p style="margin-top:14px">© 2026 BonusVault</p>
</div></footer>
{sticky}
<div class="toast" id="toast">Code copied</div>
<script>
document.querySelectorAll('.go-copy').forEach(function(a){{a.addEventListener('click',function(){{var c=a.getAttribute('data-code'),n=a.getAttribute('data-name'),t=document.getElementById('toast');try{{navigator.clipboard.writeText(c)}}catch(e){{}}a.textContent='Code copied – continue to '+n;if(t){{t.textContent='Code '+c+' copied';t.classList.add('show');setTimeout(function(){{t.classList.remove('show')}},2200)}}}})}});
document.querySelectorAll('.copy').forEach(function(b){{b.addEventListener('click',function(){{var code=b.getAttribute('data-code');var t=document.getElementById('toast');function done(){{t.textContent='Code '+code.toUpperCase()+' copied';t.classList.add('show');setTimeout(function(){{t.classList.remove('show')}},1600)}}try{{navigator.clipboard.writeText(code).then(done,done)}}catch(e){{done()}}}})}});
</script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "4934c7cfb1ab488e8a4f767b491674e8"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""

os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
open(os.path.join(OUT, "assets", "review.css"), "w").write(CSS.strip() + "\n")
for c in CASINOS:
    d = os.path.join(OUT, c["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page(c))
print("ok")
