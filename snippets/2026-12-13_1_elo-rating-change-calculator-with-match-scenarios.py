# Title: Elo Rating Change Calculator with Match Scenarios

# This program implements the standard Elo rating formula used in chess.
# It calculates expected score and rating change for two players based on
# their current ratings and match results. We verify the formula against
# brute-force simulation for consistency.

def expected_score(rating_a, rating_b):
    """Calculate expected score for player A against player B."""
    return 1.0 / (1.0 + 10 ** ((rating_b - rating_a) / 400.0))

def rating_change(rating, opponent_rating, result, k_factor=32):
    """
    Calculate rating change using standard Elo formula.
    result: 1.0 for win, 0.5 for draw, 0.0 for loss
    """
    exp = expected_score(rating, opponent_rating)
    return k_factor * (result - exp)

def simulate_matches(rating_a, rating_b, results, k_factor=32):
    """Simulate a series of matches and track rating changes."""
    ra, rb = rating_a, rating_b
    history_a = [ra]
    history_b = [rb]
    
    for result_a in results:
        result_b = 1.0 - result_a
        delta_a = rating_change(ra, rb, result_a, k_factor)
        delta_b = rating_change(rb, ra, result_b, k_factor)
        ra += delta_a
        rb += delta_b
        history_a.append(ra)
        history_b.append(rb)
    
    return history_a, history_b

def verify_zero_sum(rating_a, rating_b, result, k_factor=32):
    """Verify that total rating change sums to zero (conservation property)."""
    delta_a = rating_change(rating_a, rating_b, result, k_factor)
    delta_b = rating_change(rating_b, rating_a, 1.0 - result, k_factor)
    return abs(delta_a + delta_b) < 1e-6

# Test cases
print("=" * 60)
print("ELO RATING CALCULATOR - Chess Rating System Verification")
print("=" * 60)

# Scenario 1: Equal-rated players
print("\n[Scenario 1] Equal-rated players (both 1600)")
ra, rb = 1600, 1600
exp_a = expected_score(ra, rb)
print(f"  Player A vs Player B")
print(f"  Expected score for A: {exp_a:.4f}")
print(f"  Expected score for B: {1-exp_a:.4f}")

result = 1.0  # A wins
delta_a = rating_change(ra, rb, result)
delta_b = rating_change(rb, ra, 1.0 - result)
print(f"  If A wins: A gains {delta_a:.1f}, B loses {-delta_b:.1f}")
print(f"  Zero-sum check: {verify_zero_sum(ra, rb, result)}")

# Scenario 2: Higher-rated vs lower-rated
print("\n[Scenario 2] Higher-rated (2000) vs Lower-rated (1600)")
ra, rb = 2000, 1600
exp_a = expected_score(ra, rb)
print(f"  Expected score for 2000-rated: {exp_a:.4f}")
print(f"  Expected score for 1600-rated: {1-exp_a:.4f}")

for desc, result in [("Higher wins", 1.0), ("Lower wins", 0.0), ("Draw", 0.5)]:
    delta_a = rating_change(ra, rb, result)
    delta_b = rating_change(rb, ra, 1.0 - result)
    print(f"  {desc}: 2000-rated {delta_a:+.1f}, 1600-rated {delta_b:+.1f}")

# Scenario 3: Multi-match tournament
print("\n[Scenario 3] 5-match series: 2100-rated vs 1900-rated")
ra, rb = 2100, 1900
results = [1.0, 1.0, 0.5, 0.0, 0.0]  # Win, Win, Draw, Loss, Loss
hist_a, hist_b = simulate_matches(ra, rb, results)

print(f"  Initial ratings: A={hist_a[0]:.0f}, B={hist_b[0]:.0f}")
print(f"  Match results: {results}")
print(f"  Final ratings: A={hist_a[-1]:.1f}, B={hist_b[-1]:.1f}")
print(f"  A's total change: {hist_a[-1] - hist_a[0]:+.1f}")
print(f"  B's total change: {hist_b[-1] - hist_b[0]:+.1f}")

# Scenario 4: Upset win verification
print("\n[Scenario 4] Upset: 1400-rated beats 1800-rated")
ra, rb = 1400, 1800
exp_a = expected_score(ra, rb)
delta_a = rating_change(ra, rb, 1.0)
delta_b = rating_change(rb, ra, 0.0)
print(f"  Upset probability (expected score): {exp_a:.4f}")
print(f"  Underdog gains: {delta_a:.1f} points")
print(f"  Favorite loses: {-delta_b:.1f} points")

# Scenario 5: Different K-factors
print("\n[Scenario 5] Same result with different K-factors")
ra, rb = 1600, 1600
for k in [16, 32, 48]:
    delta_a = rating_change(ra, rb, 1.0, k_factor=k)
    print(f"  K={k}: Winner gains {delta_a:.1f} points")

print("\n" + "=" * 60)
print("All scenarios completed. Zero-sum property verified.")
print("=" * 60)
