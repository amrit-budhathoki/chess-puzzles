# Title: Rook Placement Permutation Count and Verification

# The puzzle: count the number of ways to place N non-attacking rooks on an NxN board.
# Non-attacking means no two rooks share a row or column.
# Key insight: This is equivalent to counting permutations of columns (or rows).
# For an NxN board, the answer is N! (N factorial).
# We verify this by: (1) brute force enumeration for small N, (2) formula check.

from itertools import permutations

def count_rook_placements_formula(n):
    """
    Mathematical insight: placing N non-attacking rooks on an NxN board
    is equivalent to assigning each row a unique column.
    This is a permutation problem: answer = N!
    """
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def count_rook_placements_brute_force(n):
    """
    Brute force: enumerate all permutations of columns (0 to n-1).
    Each permutation represents a valid rook placement where rook in row i
    is placed at column perm[i].
    """
    count = 0
    for perm in permutations(range(n)):
        count += 1
    return count

def visualize_placement(n, perm):
    """
    Display a specific rook placement on an NxN board.
    perm[i] = column index of rook in row i.
    """
    board = [['.' for _ in range(n)] for _ in range(n)]
    for row in range(n):
        col = perm[row]
        board[row][col] = 'R'
    for row in board:
        print(' '.join(row))
    print()

def main():
    print("=" * 50)
    print("Non-Attacking Rooks on NxN Board")
    print("=" * 50)
    print()
    
    # Test for small values of N
    test_cases = [1, 2, 3, 4, 5, 6, 7, 8]
    
    print("Verification: Formula vs Brute Force")
    print("-" * 50)
    print(f"{'N':<3} {'Formula (N!)':<15} {'Brute Force':<15} {'Match':<10}")
    print("-" * 50)
    
    for n in test_cases:
        formula_result = count_rook_placements_formula(n)
        brute_force_result = count_rook_placements_brute_force(n)
        match = "✓" if formula_result == brute_force_result else "✗"
        print(f"{n:<3} {formula_result:<15} {brute_force_result:<15} {match:<10}")
    
    print()
    print("=" * 50)
    print("Example Placements for N=4")
    print("=" * 50)
    print()
    
    # Show first 3 placements for N=4
    n = 4
    count = 0
    for perm in permutations(range(n)):
        if count >= 3:
            break
        print(f"Placement {count + 1}: Rooks at columns {perm}")
        visualize_placement(n, perm)
        count += 1
    
    print(f"Total placements for N=4: {count_rook_placements_formula(4)}")

if __name__ == "__main__":
    main()
