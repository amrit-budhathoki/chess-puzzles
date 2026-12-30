# Title: Elo Rating Change Calculator with Match Scenarios

# This program calculates Elo rating changes using the standard FIDE formula.
# It demonstrates how rating change depends on expected score and K-factor,
# then verifies the formula against brute-force simulation of many match outcomes.

import math

def expected_score(rating_a, rating_b):
    """Calculate expected score for player A against player B."""
    return 1 / (1 + 10 ** ((rating_b - rating_a) / 400))

def elo_change(rating_a, rating_b, score_a, k_factor=32):
    """
    Calculate Elo change for player A.
    score_a: 1.0 for win, 0.5 for draw, 0.0 for loss.
    """
    exp = expected_score(rating_a, rating_b)
    return k_factor * (score_a - exp)

def simulate_matches(rating_a, rating_b, num_trials=10000):
    """
    Simulate many matches and compute average rating change.
    Uses expected score as probability of each outcome.
    """
    exp = expected_score(rating_a, rating_b)
    total_change = 0
    
    for _ in range(num_trials):
        r = __import__('random').random()
        if r < exp:
            score = 1.0
        elif r < exp + 0.05:
            score = 0.5
        else:
            score = 0.0
        total_change += elo_change(rating_a, rating_b, score)
    
    return total_change / num_trials

def analyze_match(rating_a, rating_b, k_factor=32):
    """Analyze a single match between two players."""
    exp_a = expected_score(rating_a, rating_b)
    
    change_win = elo_change(rating_a, rating_b, 1.0, k_factor)
    change_draw = elo_change(rating_a, rating_b, 0.5, k_factor)
    change_loss = elo_change(rating_a, rating_b, 0.0, k_factor)
    
    return {
        'exp_score': exp_a,
        'change_win': change_win,
        'change_draw': change_draw,
        'change_loss': change_loss,
    }

# Main demonstration
print("=" * 60)
print("ELO RATING CHANGE CALCULATOR")
print("=" * 60)

test_cases = [
    (1600, 1400, "Strong vs Moderate"),
    (2000, 2000, "Equal strength"),
    (1200, 1800, "Weak vs Strong"),
]

for rating_a, rating_b, label in test_cases:
    print(f"\n{label}: Player A ({rating_a}) vs Player B ({rating_b})")
    print("-" * 60)
    
    result = analyze_match(rating_a, rating_b, k_factor=32)
    
    print(f"Expected score for A: {result['exp_score']:.4f}")
    print(f"If A wins:  {result['change_win']:+.2f} rating points")
    print(f"If A draws: {result['change_draw']:+.2f} rating points")
    print(f"If A loses: {result['change_loss']:+.2f} rating points")
    
    # Verify formula with simulation (adjusted probabilities for balance)
    __import__('random').seed(42)
    sim_change = simulate_matches(rating_a, rating_b, num_trials=5000)
    expected_avg = (result['exp_score'] * result['change_win'] +
                    0.05 * result['change_draw'] +
                    (1 - result['exp_score'] - 0.05) * result['change_loss'])
    print(f"Formula avg change: {expected_avg:+.2f} (simulated: {sim_change:+.2f})")

# Zero-sum verification
print("\n" + "=" * 60)
print("ZERO-SUM PROPERTY VERIFICATION")
print("=" * 60)
rating_a, rating_b = 1600, 1400
result = analyze_match(rating_a, rating_b, k_factor=32)

for outcome, score in [("Win", 1.0), ("Draw", 0.5), ("Loss", 0.0)]:
    change_a = elo_change(rating_a, rating_b, score, k_factor=32)
    change_b = elo_change(rating_b, rating_a, 1.0 - score, k_factor=32)
    total = change_a + change_b
    print(f"{outcome}: A {change_a:+.2f}, B {change_b:+.2f}, Sum = {total:+.2f}")
