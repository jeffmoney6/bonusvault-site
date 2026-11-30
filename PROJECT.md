# BonusVault – projektöversikt

**Mål:** Engelsk affiliatesajt som jämför bonuskoder för crypto-casinon. Intäkter via affiliatekoder. Trafiken ska komma från Google och Bing (SEO). Sajten får inte rikta sig mot Sverige eller andra länder där casinona är spärrade.

**Regler:**
- Ingen VPN-marknadsföring.
- Ingen marknadsföring på sociala medier (svensk lag om främjande av olicensierat spel och X:s regler för EU).
- Inga påhittade recensioner eller betyg. Betygen bygger bara på casinonas publicerade villkor.
- Kod och bygge görs i Claude-chatten. Andra AI:er (t.ex. Grok) bidrar med idéer och granskning, inte direkta ändringar i repot.

**Domän:** https://bonusvaultcodes.com (Cloudflare Registrar). Kopplad som custom domain (apex + www) till Workern bonusvault-site. Workern skickar www och den gamla workers.dev-adressen vidare med 301 till bonusvaultcodes.com.

**Sajten i dag:**
- 27 sidor: startsida, 4 casinosidor (Stake, Gamdom, Roobet, Shuffle), guider, jämförelser, Sports betting bonuses, kalkylatorer för omsättningskrav och rakeback, tre Stake-sidor (weekly bonus calculator, promo code for existing users, where to enter the promo code), samt How we rate, About, Affiliate disclosure, Privacy policy, Contact och Responsible gambling.
- Design med lottlappar/kuponger (ljust papper, gult, mörkblått). Typsnitt: Big Shoulders Display, Courier Prime och Public Sans.
- Spärr per casino och land i Cloudflare Worker (`src/worker.js`). Sverige är spärrat för alla. Googles och Bings hämtare släpps igenom (UA + ASN).
- BonusVault-betyg: Stake 8,3, Gamdom 8,2, Roobet 8,1, Shuffle 7,1 (`tools/scores.py`).
- Canonical-taggar, og:image per casino, favicon, strukturerad data (FAQ, brödsmulor, WebSite/Organization på startsidan) och Cloudflare Web Analytics.
- Månaden i titlarna styrs av `tools/site_config.py` (byts en gång i månaden). Sajtkartans lastmod och "Updated"-datumet ändras bara när sidans innehåll faktiskt ändras.
- Registrerad i Google Search Console (sajtkarta "Lyckades") och skickad till Bing via IndexNow.

**Koder:** Stake BONUSVAULT · Shuffle BONUSVAULT · Gamdom DREAMBIG · Roobet VAULRBONUS (stavfelet är medvetet behållet).

**Sportbonusar (fakta):** Stake har en sportversion av 200%-bonusen (40x, bara spel upp till 1 % av insättningen räknas). Gamdoms 15 % rakeback gäller även sport. Shuffle har en separat sportbonus. Roobet har ingen egen välkomstbonus för sport.

**Läge 28 november 2026 (på den gamla adressen):** 9 exponeringar, 0 klick, genomsnittlig position 16,6. 1 sida indexerad, 19 "Upptäckt – inte indexerad". Det var anledningen till att sajten flyttades till egen domän.

**Nästa steg:**
1. Lägga till bonusvaultcodes.com i Bing Webmaster Tools.
2. Följa Search Console varje vecka: indexerade sidor, exponeringar och position.
3. Bygga fler long-tail-sidor utifrån de sökningar som syns där. Idéer: gamdom rakeback calculator, roobet cashback, stake promo code canada (med Ontario-varning). Spanska sidor för Latinamerika först efter landskoll.
4. Senare: riktiga loggor från casinonas affiliatepaneler.

Se `README.md` för hur koden är uppbyggd och hur sidorna byggs om.
