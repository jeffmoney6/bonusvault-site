# Generates 1200x630 social preview images (og:image) in the ticket style.
# Usage: python3 tools/og_images.py public
import os, sys
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(sys.argv[1], "assets", "og")
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
PAPER, INK, TICKET, STAMP = "#EEF1EA", "#17213A", "#FFD84D", "#C7362C"

def font(name, size, wght=None):
    f = ImageFont.truetype(os.path.join(FD, name), size)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f

CARDS = {
 "default": ("CRYPTO CASINO", "BONUS CODES", "Bonuses, wagering and KYC compared", None),
 "stake":   ("STAKE PROMO CODE", "BONUSVAULT", "200% first deposit bonus", "200%"),
 "shuffle": ("SHUFFLE REFERRAL CODE", "BONUSVAULT", "200% first deposit match", "200%"),
 "gamdom":  ("GAMDOM PROMO CODE", "DREAMBIG", "15% instant rakeback for 7 days", "15%"),
 "roobet":  ("ROOBET PROMO CODE", "VAULRBONUS", "20% cashback on your first 7 days", "20%"),
}

def ticket_shape(d, x0, y0, x1, y1, r=34):
    d.rectangle([x0, y0, x1, y1], fill=TICKET, outline=INK, width=6)
    my = (y0 + y1) // 2
    d.pieslice([x0 - r, my - r, x0 + r, my + r], -90, 90, fill=PAPER, outline=INK, width=6)
    d.pieslice([x1 - r, my - r, x1 + r, my + r], 90, 270, fill=PAPER, outline=INK, width=6)
    d.rectangle([x0 - 4, my - r + 4, x0 + 2, my + r - 4], fill=PAPER)
    d.rectangle([x1 - 2, my - r + 4, x1 + 4, my + r - 4], fill=PAPER)

def make(key):
    kicker, code, sub, big = CARDS[key]
    im = Image.new("RGB", (1200, 630), PAPER)
    d = ImageDraw.Draw(im)
    # header
    d.text((70, 52), "BonusVault", font=font("BigShouldersDisplay[wght].ttf", 54, 900), fill=INK)
    d.text((1130, 66), "bonusvaultcodes.com", font=font("CourierPrime-Bold.ttf", 30), fill=INK, anchor="ra")
    # ticket
    x0, y0, x1, y1 = 70, 150, 1130, 560
    ticket_shape(d, x0, y0, x1, y1)
    stub = 860
    for y in range(y0 + 16, y1 - 10, 22):  # perforation
        d.line([stub, y, stub, y + 11], fill=INK, width=5)
    d.text((115, 195), kicker, font=font("PublicSans[wght].ttf", 34, 800), fill=INK)
    size = 150 if len(code) <= 10 else 120
    d.text((110, 245), code, font=font("BigShouldersDisplay[wght].ttf", size, 900), fill=INK)
    d.text((115, 470), sub, font=font("PublicSans[wght].ttf", 34, 600), fill=INK)
    if big:
        d.text(((stub + x1) // 2, 300), big, font=font("BigShouldersDisplay[wght].ttf", 110, 900), fill=STAMP, anchor="mm")
        d.text(((stub + x1) // 2, 395), "USE CODE", font=font("CourierPrime-Bold.ttf", 34), fill=INK, anchor="mm")
    else:
        d.text(((stub + x1) // 2, 340), "18+", font=font("BigShouldersDisplay[wght].ttf", 110, 900), fill=STAMP, anchor="mm")
    d.text((70, 585), "18+ only. Gamble responsibly. Terms set by each operator.", font=font("PublicSans[wght].ttf", 22, 500), fill=INK)
    os.makedirs(OUT, exist_ok=True)
    if os.path.exists(os.path.join(OUT, f"{key}.png")): return
    im.save(os.path.join(OUT, f"{key}.png"), optimize=True)

for k in CARDS: make(k)
print("ok", len(CARDS))
