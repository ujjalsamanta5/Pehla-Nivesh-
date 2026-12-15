from app.services.simulation.monte_carlo import regret_simulation

def test_probabilities_in_range():
    r = regret_simulation(300, 5)
    assert 0 <= r["prob_below_invested"] <= 1
