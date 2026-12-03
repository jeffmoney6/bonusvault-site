# Single source of truth for BonusVault scores. Criteria are based only on each casino's
# published terms (not hands-on payout testing) – this is stated on the methodology page.
CRITERIA = [
    ("value", "Bonus value", 30, "How much the welcome offer is worth up front, including the minimum deposit needed."),
    ("terms", "Bonus terms", 25, "How easy the bonus is to actually use: wagering requirements and how they are applied."),
    ("range", "Product range", 20, "Casino, live casino, sportsbook and esports coverage in one account."),
    ("kyc", "Verification friction", 15, "When and how often identity verification is required."),
    ("licence", "Licence transparency", 10, "Whether the licence and operator are clearly published and verifiable."),
]
SCORES = {
    "stake":   {"value": 10, "terms": 6,  "range": 10, "kyc": 7, "licence": 8},
    "gamdom":  {"value": 7,  "terms": 10, "range": 9,  "kyc": 8, "licence": 6},
    "roobet":  {"value": 7,  "terms": 10, "range": 8,  "kyc": 8, "licence": 7},
    "shuffle": {"value": 8,  "terms": 5,  "range": 9,  "kyc": 5, "licence": 9},
}
NOTES = {
    "stake":   "Largest welcome match (200% from $10) and a huge sportsbook; 40x wagering on deposit + bonus pulls the terms score down.",
    "gamdom":  "No-wagering rakeback and strong esports coverage; Anjouan licence has lighter oversight.",
    "roobet":  "No-wagering cashback with a $5 minimum deposit; cashback is capped per day.",
    "shuffle": "Big 200% match with a named, licensed operator; $100 minimum and KYC before the bonus lower the score.",
}

def total(slug):
    s = SCORES[slug]
    return round(sum(s[k] * w for k, _, w, _ in CRITERIA) / 100, 1)

ORDER = sorted(SCORES, key=lambda s: -total(s))

if __name__ == "__main__":
    for s in ORDER:
        print(s, total(s))
