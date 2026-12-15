from app.services.guardrails.banned_phrases import check

def test_blocks_promissory_language():
    assert not check("Returns are guaranteed")["ok"]

def test_allows_neutral_text():
    assert check("Your plan may fall in value")["ok"]
