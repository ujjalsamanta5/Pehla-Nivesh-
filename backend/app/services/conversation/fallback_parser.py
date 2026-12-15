import re

FEAR_WORDS = ["loss", "lose", "dar", "डर", "नुकसान", "cheat", "fraud", "risk"]

def parse_text(text: str) -> dict:
    t = text.lower()
    amounts = [int(a.replace(",", "")) for a in re.findall(r"₹?\s?(\d[\d,]*)", text)]
    return {
        "amounts": amounts,
        "has_fd": "fd" in t or "fixed deposit" in t,
        "has_gold": "gold" in t or "sona" in t or "सोना" in t,
        "fear_signals": [w for w in FEAR_WORDS if w in t],
    }
