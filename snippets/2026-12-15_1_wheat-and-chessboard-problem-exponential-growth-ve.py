# Title: Wheat and Chessboard Problem - Exponential Growth Verification

# The wheat and chessboard problem: a legendary tale where a chess master asks for
# payment in grains of wheat, doubling on each square (1, 2, 4, 8, ..., 2^63).
# We compute the total using the closed formula (2^64 - 1) and verify against
# brute force summation for small boards to demonstrate exponential growth.

def wheat_formula(squares):
    """Closed formula: sum of 2^0 + 2^1 + ... + 2^(n-1) = 2^n - 1"""
    return 2 ** squares - 1

def wheat_brute_force(squares):
    """Sum grains square by square: 1 + 2 + 4 + ... + 2^(squares-1)"""
    total = 0
    for i in range(squares):
        total += 2 ** i
    return total

def visualize_growth(squares):
    """Show the exponential growth on a mini board"""
    print(f"\nGrains per square (first {min(squares, 10)} squares):")
    for i in range(min(squares, 10)):
        grains = 2 ** i
        bar_length = min(grains.bit_length(), 50)
        bar = "█" * bar_length
        print(f"  Square {i+1:2d}: {grains:>20,} grains {bar}")
    if squares > 10:
        print(f"  ... ({squares - 10} more squares)")

# Verify formula against brute force for small boards
print("=== Formula Verification ===")
for n in [8, 16, 20]:
    formula_result = wheat_formula(n)
    brute_result = wheat_brute_force(n)
    match = "✓" if formula_result == brute_result else "✗"
    print(f"Board size {n:2d}: {match} Formula={formula_result:,} Brute={brute_result:,}")

# Full 8x8 chessboard
print("\n=== Standard 8×8 Chessboard ===")
squares_8x8 = 64
total_8x8 = wheat_formula(squares_8x8)
print(f"Total grains on 64 squares: {total_8x8:,}")
print(f"In scientific notation: {total_8x8:.3e}")

# Convert to practical measures
grams_per_grain = 0.065  # approximately 65mg per grain of wheat
kg_total = (total_8x8 * grams_per_grain) / 1_000_000
metric_tons = kg_total / 1000
print(f"\nPhysical representation:")
print(f"  Total mass: {kg_total:,.0f} kg = {metric_tons:,.0f} metric tons")
print(f"  World wheat production (annual): ~750 million metric tons")
print(f"  This puzzle requires: {metric_tons / 750_000_000:.1%} of global annual production")

# Show exponential growth pattern
visualize_growth(64)

print(f"\n=== Exponential Growth Rate ===")
print(f"Last square (64th) alone contains: {2**63:,} grains")
print(f"Last square is {2**63 / total_8x8 * 100:.1f}% of the entire board")
print(f"All previous 63 squares combined: {total_8x8 - 2**63:,} grains")
