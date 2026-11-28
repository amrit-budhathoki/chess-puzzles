# Title: Wheat and Chessboard Problem - Exponential Growth Verification

# The wheat and chessboard problem: a legendary puzzle where grains of wheat
# are placed on a chessboard such that square 1 gets 1 grain, square 2 gets 2 grains,
# square 3 gets 4 grains, and so on—doubling each time (2^(n-1) grains on square n).
# We calculate total grains and verify the formula against brute force for verification.

def wheat_brute_force(squares):
    """Calculate total grains by summing each square individually."""
    total = 0
    for square in range(1, squares + 1):
        grains = 2 ** (square - 1)
        total += grains
    return total


def wheat_formula(squares):
    """Calculate total grains using closed formula: 2^n - 1."""
    return 2 ** squares - 1


def print_board_sample(squares=8, show_grains=False):
    """Display a text representation of the board with grain counts."""
    print("\nChessboard visualization (first 8 squares):")
    print("┌────┬────┬────┬────┬────┬────┬────┬────┐")
    for sq in range(1, min(squares + 1, 9)):
        grains = 2 ** (sq - 1)
        if show_grains:
            label = f"{grains:>3}" if grains < 1000 else f"{grains//1000}K"
        else:
            label = f"2^{sq-1}".rjust(3)
        print(f"│{label:^4}", end="")
    print("│")
    print("└────┴────┴────┴────┴────┴────┴────┴────┘")


def format_number(n):
    """Format large numbers with commas for readability."""
    return f"{n:,}"


def main():
    print("=" * 70)
    print("THE WHEAT AND CHESSBOARD PROBLEM")
    print("=" * 70)
    
    # Verification: test formula against brute force for small cases
    print("\n[Verification: Formula vs Brute Force]")
    for n in [4, 8, 16, 32]:
        formula_result = wheat_formula(n)
        brute_result = wheat_brute_force(n)
        match = "✓" if formula_result == brute_result else "✗"
        print(f"  Squares={n:2d}: Formula={format_number(formula_result):>20s} "
              f"Brute={format_number(brute_result):>20s} {match}")
    
    # Show board visualization
    print_board_sample(8, show_grains=True)
    
    # Main calculation for full 64-square chessboard
    print("\n" + "=" * 70)
    print("FULL 64-SQUARE CHESSBOARD ANALYSIS")
    print("=" * 70)
    
    total_grains = wheat_formula(64)
    
    print(f"\nTotal grains on 64-square chessboard:")
    print(f"  {format_number(total_grains)} grains")
    
    # Last square special info
    last_square_grains = 2 ** 63
    print(f"\nGrains on square 64 alone:")
    print(f"  {format_number(last_square_grains)} grains")
    print(f"  ({last_square_grains / total_grains * 100:.2f}% of total)")
    
    # Interesting comparisons
    print(f"\nEstimated weight (assuming 1 grain ≈ 65 mg):")
    weight_kg = total_grains * 65 / 1_000_000
    weight_tons = weight_kg / 1000
    print(f"  {weight_tons:.2e} metric tons")
    print(f"  (For reference: global annual wheat production ≈ 700 million tons)")
    
    # Square-by-square summary for first and last few
    print("\n" + "=" * 70)
    print("SAMPLE SQUARE BREAKDOWN")
    print("=" * 70)
    
    print(f"\n{'Square':<8} {'Formula':<12} {'Grains':<20}")
    print("-" * 40)
    for sq in list(range(1, 5)) + [32, 63, 64]:
        grains = 2 ** (sq - 1)
        print(f"{sq:<8} 2^{sq-1:<10} {format_number(grains):<20}")


if __name__ == "__main__":
    main()
