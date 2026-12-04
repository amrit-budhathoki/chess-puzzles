# Title: N Non-Attacking Rooks via Permutation and Derangement Count

# Puzzle: Count the number of ways to place N non-attacking rooks on an N×N board.
# Key insight: N non-attacking rooks form a permutation of columns (one rook per row and column).
# There are exactly N! such placements. We verify via brute force for small N and show one solution.

def count_rook_placements_formula(n):
    """
    N non-attacking rooks on N×N board = N! (each rook in unique row and column)
    This is because we need a permutation of column positions for rows 0..N-1.
    """
    import math
    return math.factorial(n)

def count_rook_placements_bruteforce(n):
    """
    Brute force: generate all permutations of column indices and count valid placements.
    A permutation is valid if no two rooks share a row or column (guaranteed by permutation).
    """
    from itertools import permutations
    count = 0
    for perm in permutations(range(n)):
        # perm[row] = column; since it's a permutation, all columns are unique
        count += 1
    return count

def display_rook_placement(n, permutation):
    """Display a specific rook placement on the board."""
    board = [['.' for _ in range(n)] for _ in range(n)]
    for row in range(n):
        col = permutation[row]
        board[row][col] = 'R'
    for row in board:
        print(' '.join(row))

def verify_non_attacking(permutation):
    """Verify that rook placement is non-attacking."""
    n = len(permutation)
    rows = set(range(n))
    cols = set(permutation)
    # All rows covered (guaranteed)
    # All cols must be unique (guaranteed by permutation)
    return len(cols) == n and cols == set(range(n))

def main():
    print("N Non-Attacking Rooks Placement Analysis")
    print("=" * 50)
    
    # Test for small values of N
    test_cases = [1, 2, 3, 4, 5]
    
    for n in test_cases:
        formula_result = count_rook_placements_formula(n)
        bruteforce_result = count_rook_placements_bruteforce(n)
        
        match = "✓" if formula_result == bruteforce_result else "✗"
        print(f"\nN = {n}: Formula = {formula_result}, Brute Force = {bruteforce_result} {match}")
    
    # Show one example placement for N=5
    print("\n" + "=" * 50)
    print("Example: One valid placement for N=5")
    print("(identity permutation: row i has rook in column i)")
    print("=" * 50)
    
    n = 5
    example_perm = tuple(range(n))
    display_rook_placement(n, example_perm)
    
    # Verify it
    is_valid = verify_non_attacking(example_perm)
    print(f"\nPlacement is valid (non-attacking): {is_valid}")
    
    # Show formula result for larger N
    print("\n" + "=" * 50)
    print("Formula results for larger N:")
    print("=" * 50)
    for n in [6, 7, 8, 10]:
        result = count_rook_placements_formula(n)
        print(f"N = {n}: {result:,} placements")

if __name__ == '__main__':
    main()
