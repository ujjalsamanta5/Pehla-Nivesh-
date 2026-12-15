import numpy as np

def regret_simulation(monthly: float, years: int, fd_rate: float = 0.07,
                      mu: float = 0.10, sigma: float = 0.16, n: int = 5000, seed: int = 42) -> dict:
    """Plan vs saver's own FD under conservative, illustrative assumptions."""
    rng = np.random.default_rng(seed)
    months = years * 12
    invested = monthly * months
    r = rng.normal(mu / 12, sigma / np.sqrt(12), size=(n, months))
    vals = np.zeros(n)
    for m in range(months):
        vals = (vals + monthly) * (1 + r[:, m])
    fd = sum(monthly * (1 + fd_rate / 12) ** (months - m) for m in range(months))
    return {
        "invested": invested,
        "fd_value": round(float(fd)),
        "p10": round(float(np.percentile(vals, 10))),
        "median": round(float(np.median(vals))),
        "p90": round(float(np.percentile(vals, 90))),
        "prob_below_invested": round(float((vals < invested).mean()), 3),
        "prob_below_fd": round(float((vals < fd).mean()), 3),
        "assumptions": {"mu": mu, "sigma": sigma, "fd_rate": fd_rate, "illustrative": True},
    }
