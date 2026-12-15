import re
BANNED = ["guarantee", "guaranteed", "assured", "risk-free", "risk free", "sure shot", "no loss", "safe returns"]
PATTERN = re.compile("|".join(re.escape(b) for b in BANNED), re.IGNORECASE)

RISK_STATEMENT = "Mutual fund investments are subject to market risks. Read all scheme related documents carefully."

def check(text: str) -> dict:
    hits = PATTERN.findall(text)
    return {"ok": not hits, "hits": hits}

def enforce(text: str) -> str:
    if not check(text)["ok"]:
        raise ValueError("Guardrail breach: promissory language")
    return f"{text}\n\n{RISK_STATEMENT}"
