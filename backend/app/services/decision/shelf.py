def pick_fund_category(horizon_years: int, worry_level: int) -> str:
    """Approved-shelf lookup only (see data/approved_shelf/shelf.json)."""
    if worry_level >= 4 or horizon_years < 3:
        return "debt_short_duration"
    if horizon_years < 5:
        return "hybrid_conservative"
    return "index_large_cap"
