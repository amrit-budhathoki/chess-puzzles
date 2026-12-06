# Title: N Non-Attacking Rooks via Permutation and Derangement Counting

# A rook attacks all squares in its row and column.
# To place N non-attacking rooks on an NxN board, we need exactly one rook per row
# and exactly one rook per column. This is equivalent to counting permutations of columns.
# For N rooks, the count is N! (factorial). We verify this against brute-force enumeration
# and also show some example placements for visualization.

def count_rook_placements_formula(n):
    """Count N non-attacking rooks on NxN board using factorial formula."""
    import math
    return math.factorial(n)

def count_rook_placements_brute_force(n):
    """Enumerate all valid placements of N non-attacking rooks on NxN board."""
    from itertools import permutations
    count = 0
    for perm in permutations(range(n)):
        count += 1
    return count

def generate_sample_placements(n, limit=5):
    """Generate sample placements of N non-attacking rooks."""
    from itertools import permutations
    placements = []
    for i, perm in enumerate(permutations(range(n))):
        if i >= limit:
            break
        placements.append(perm)
    return placements

def draw_board(n, rook_positions):
    """Draw an NxN board with rooks placed at given positions.
    rook_positions is a tuple/list where index i represents row i,
    and value is the column of the rook in that row."""
    board = [['.' for _ in range(n)] for _ in range(n)]
    for row, col in enumerate(rook_positions):
        board[row][col] = 'R'
    for row in board:
        print(' '.join(row))
    print()

def verify_valid_placement(n, rook_positions):
    """Verify that rook placement is valid (one per row, one per column)."""
    if len(rook_positions) != n:
        return False
    if len(set(rook_positions)) != n:
        return False
    if not all(0 <= col < n for col in rook_positions):
        return False
    return True

def main():
    print("N Non-Attacking Rooks on NxN Board\n")
    print("=" * 50)
    
    # Test for small values
    test_sizes = [1, 2, 3, 4, 5]
    
    print("\nVerifying formula N! against brute force:\n")
    for n in test_sizes:
        formula_result = count_rook_placements_formula(n)
        brute_force_result = count_rook_placements_brute_force(n)
        match = "✓" if formula_result == brute_force_result else "✗"
        print(f"N={n}: Formula={formula_result}, Brute Force={brute_force_result} {match}")
    
    # Show sample placements for N=4
    print("\n" + "=" * 50)
    print("\nSample placements for N=4 (first 5):\n")
    n = 4
    samples = generate_sample_placements(n, limit=5)
    for i, placement in enumerate(samples, 1):
        print(f"Placement {i}: {placement}")
        draw_board(n, placement)
        assert verify_valid_placement(n, placement), f"Invalid placement: {placement}"
    
    # Summary
    print("=" * 50)
    print(f"\nTotal valid placements of 4 non-attacking rooks on 4x4 board: {count_rook_placements_formula(4)}")
    print(f"Formula: N! = 4! = {count_rook_placements_formula(4)}")

if __name__ == "__main__":
    main()
