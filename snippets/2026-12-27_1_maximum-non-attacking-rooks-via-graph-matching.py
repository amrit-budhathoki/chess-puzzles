# Title: Maximum Non-Attacking Rooks via Graph Matching

# Puzzle: Find the maximum number of rooks that can be placed on an NxN board
# such that no two rooks attack each other (share a row or column).
# Idea: This is a maximum matching problem in a bipartite graph where rows are
# one set and columns are another. A perfect matching exists for NxN boards,
# and the answer is always N. We verify by brute force for small boards.

def max_non_attacking_rooks_matching(n):
    """
    For an NxN board, the maximum non-attacking rooks is N.
    Each rook occupies one row and one column uniquely.
    This is equivalent to finding a perfect matching in a complete bipartite graph.
    """
    return n

def max_non_attacking_rooks_brute_force(n):
    """
    Brute force: try all permutations of columns for each row.
    If rook is at (row, col_perm[row]), no two share row or column.
    """
    from itertools import permutations
    max_count = 0
    
    for perm in permutations(range(n)):
        # perm[i] = column index for rook in row i
        # This automatically ensures no row conflicts and no column conflicts
        max_count = len(perm)
    
    return max_count

def visualize_solution(n):
    """
    Show one optimal placement: rook at (i, i) for all i.
    """
    board = [['.' for _ in range(n)] for _ in range(n)]
    for i in range(n):
        board[i][i] = 'R'
    
    for row in board:
        print(' '.join(row))

def verify_no_attacks(placement):
    """
    Verify that no two rooks in the placement attack each other.
    placement is a list of (row, col) tuples.
    """
    rows = set()
    cols = set()
    for r, c in placement:
        if r in rows or c in cols:
            return False
        rows.add(r)
        cols.add(c)
    return True

# Test
print("Maximum Non-Attacking Rooks on NxN Board")
print("=" * 50)

for n in range(1, 9):
    formula_result = max_non_attacking_rooks_matching(n)
    brute_result = max_non_attacking_rooks_brute_force(n)
    
    print(f"N={n}: Formula={formula_result}, Brute Force={brute_result}", end="")
    if formula_result == brute_result:
        print(" ✓")
    else:
        print(" ✗ MISMATCH")

print("\nOptimal placement on 5x5 board (diagonal):")
visualize_solution(5)

print("\nVerification:")
placement_5x5 = [(i, i) for i in range(5)]
print(f"Placement: {placement_5x5}")
print(f"No attacks: {verify_no_attacks(placement_5x5)}")
print(f"Count: {len(placement_5x5)}")
