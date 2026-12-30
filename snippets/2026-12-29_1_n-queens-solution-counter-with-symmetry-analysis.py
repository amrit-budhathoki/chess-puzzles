# Title: N-Queens Solution Counter with Symmetry Analysis

# This program counts all valid N-Queens solutions for small board sizes (N=4 to 8)
# using backtracking with constraint propagation. We verify results against brute force
# for N=4, then display symmetry properties of the solutions (rotational/reflective).
# The key insight: prune early by tracking column, diagonal, and anti-diagonal occupancy.

def count_n_queens(n):
    """Count all valid N-Queens solutions using backtracking."""
    solutions = []
    cols = set()
    diag = set()      # row - col
    anti_diag = set() # row + col
    
    def backtrack(row, board):
        if row == n:
            solutions.append(board[:])
            return
        
        for col in range(n):
            if col in cols or (row - col) in diag or (row + col) in anti_diag:
                continue
            
            cols.add(col)
            diag.add(row - col)
            anti_diag.add(row + col)
            board.append(col)
            
            backtrack(row + 1, board)
            
            board.pop()
            cols.remove(col)
            diag.remove(row - col)
            anti_diag.remove(row + col)
    
    backtrack(0, [])
    return solutions

def brute_force_n_queens(n):
    """Brute force: try all n^n permutations (slow, for verification only)."""
    from itertools import permutations
    count = 0
    for perm in permutations(range(n)):
        valid = True
        for i in range(n):
            for j in range(i + 1, n):
                if abs(i - j) == abs(perm[i] - perm[j]):
                    valid = False
                    break
            if not valid:
                break
        if valid:
            count += 1
    return count

def board_to_string(solution):
    """Convert solution (list of column positions) to ASCII board."""
    n = len(solution)
    board = [['.' for _ in range(n)] for _ in range(n)]
    for row, col in enumerate(solution):
        board[row][col] = 'Q'
    return '\n'.join(' '.join(row) for row in board)

def count_symmetries(solutions):
    """Count unique solutions considering rotational and reflectional symmetry."""
    n = len(solutions[0]) if solutions else 0
    
    def rotate_90(sol):
        """Rotate solution 90 degrees clockwise."""
        return tuple(n - 1 - sol[i] for i in range(n))
    
    def reflect_vertical(sol):
        """Reflect solution vertically (flip columns)."""
        return tuple(n - 1 - col for col in sol)
    
    unique = set()
    for sol in solutions:
        sol_tuple = tuple(sol)
        canonical = min(
            sol_tuple,
            rotate_90(sol_tuple),
            rotate_90(rotate_90(sol_tuple)),
            rotate_90(rotate_90(rotate_90(sol_tuple))),
            reflect_vertical(sol_tuple),
            reflect_vertical(rotate_90(sol_tuple)),
            reflect_vertical(rotate_90(rotate_90(sol_tuple))),
            reflect_vertical(rotate_90(rotate_90(rotate_90(sol_tuple))))
        )
        unique.add(canonical)
    return len(unique)

# Main execution
print("N-Queens Solution Counter with Verification")
print("=" * 50)

for n in range(4, 9):
    solutions = count_n_queens(n)
    count = len(solutions)
    
    # Verify against brute force for small N
    if n <= 6:
        brute_count = brute_force_n_queens(n)
        match = "✓" if count == brute_count else "✗"
        print(f"\nN={n}: {count} solutions {match} (brute force: {brute_count})")
    else:
        print(f"\nN={n}: {count} solutions")
    
    unique = count_symmetries(solutions)
    print(f"       {unique} unique (up to symmetry)")
    
    if n == 4:
        print(f"\nFirst solution for N=4:")
        print(board_to_string(solutions[0]))

print("\n" + "=" * 50)
print("Expected values: N=4→2, N=5→10, N=6→4, N=7→40, N=8→92")
