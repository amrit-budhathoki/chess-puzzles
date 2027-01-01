# Title: Minimum Queens to Cover All Squares

# Puzzle: Find the minimum number of queens needed to attack/occupy every square
# on an n×n chessboard. A queen attacks all squares in its row, column, and diagonals.
# Solution: Use backtracking with pruning. A queen placed at (r,c) covers many squares.
# We verify results against brute force for small boards (n ≤ 5).

def get_attacked_squares(r, c, n):
    """Return set of squares attacked or occupied by queen at (r,c) on n×n board."""
    attacked = set()
    attacked.add((r, c))
    for i in range(n):
        attacked.add((r, i))
        attacked.add((i, c))
    for i in range(n):
        if 0 <= r + i < n and 0 <= c + i < n:
            attacked.add((r + i, c + i))
        if 0 <= r - i < n and 0 <= c + i < n:
            attacked.add((r - i, c + i))
        if 0 <= r + i < n and 0 <= c - i < n:
            attacked.add((r + i, c - i))
        if 0 <= r - i < n and 0 <= c - i < n:
            attacked.add((r - i, c - i))
    return attacked

def min_queens_backtrack(n):
    """Find minimum queens to cover all squares via backtracking."""
    all_squares = {(r, c) for r in range(n) for c in range(n)}
    best = [None]
    
    def backtrack(covered, queens, start_pos):
        if covered == all_squares:
            if best[0] is None or len(queens) < len(best[0]):
                best[0] = queens[:]
            return
        if best[0] and len(queens) >= len(best[0]):
            return
        
        for pos in range(start_pos, n * n):
            r, c = pos // n, pos % n
            new_covered = covered | get_attacked_squares(r, c, n)
            queens.append((r, c))
            backtrack(new_covered, queens, pos + 1)
            queens.pop()
    
    backtrack(set(), [], 0)
    return best[0] if best[0] else []

def min_queens_bruteforce(n):
    """Brute force: try all subsets of squares in increasing size."""
    from itertools import combinations
    all_squares = {(r, c) for r in range(n) for c in range(n)}
    
    for num_queens in range(1, n * n + 1):
        for queen_combo in combinations(all_squares, num_queens):
            covered = set()
            for r, c in queen_combo:
                covered |= get_attacked_squares(r, c, n)
            if covered == all_squares:
                return sorted(queen_combo)
    return []

def draw_board(n, queens):
    """Draw board with queens marked as Q."""
    board = [['.' for _ in range(n)] for _ in range(n)]
    for r, c in queens:
        board[r][c] = 'Q'
    for row in board:
        print(' '.join(row))
    print()

print("Minimum Queens to Cover All Squares\n")
print("=" * 40)

for n in range(1, 6):
    print(f"\nBoard size: {n}×{n}")
    result_backtrack = min_queens_backtrack(n)
    result_bruteforce = min_queens_bruteforce(n)
    
    print(f"Backtracking result: {len(result_backtrack)} queens")
    print(f"Brute force result: {len(result_bruteforce)} queens")
    
    if len(result_backtrack) == len(result_bruteforce):
        print("✓ Results match!")
    else:
        print("✗ Mismatch detected!")
    
    draw_board(n, result_backtrack)

print("=" * 40)
print("\nKey observation: For covering (not just attacking),")
print("minimum queens ≈ n/2 for larger boards (rough heuristic).")
print("Each queen covers O(3n) squares, total needed ≈ n²/(3n) = n/3 to n/2.")
