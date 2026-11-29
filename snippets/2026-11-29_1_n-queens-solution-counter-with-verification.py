# Title: N-Queens Solution Counter with Verification

# This program counts all valid solutions to the N-Queens problem for board sizes
# 1 through 8. It uses backtracking with constraint checking (no two queens on same
# row, column, or diagonal). Results are verified against a brute-force approach
# for N≤5 to ensure correctness before scaling to larger boards.

def count_queens_backtrack(n):
    """Count N-Queens solutions using backtracking."""
    solutions = []
    board = [-1] * n
    
    def is_safe(row, col):
        for prev_row in range(row):
            prev_col = board[prev_row]
            if prev_col == col:
                return False
            if abs(prev_row - row) == abs(prev_col - col):
                return False
        return True
    
    def backtrack(row):
        if row == n:
            solutions.append(board[:])
            return
        for col in range(n):
            if is_safe(row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1
    
    backtrack(0)
    return len(solutions), solutions

def count_queens_bruteforce(n):
    """Brute-force N-Queens counter (slow, only for verification)."""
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

def print_board(solution):
    """Print a single N-Queens solution as a text board."""
    n = len(solution)
    for row in range(n):
        line = ""
        for col in range(n):
            if solution[row] == col:
                line += "♛ "
            else:
                line += "· "
        print(line)
    print()

# Known formula for N-Queens solutions
known_solutions = {
    1: 1, 2: 0, 3: 0, 4: 2, 5: 10, 6: 4, 7: 40, 8: 92
}

print("=" * 50)
print("N-QUEENS SOLUTION COUNTER")
print("=" * 50)

# Verify backtracking against brute force for small N
print("\nVERIFICATION (backtracking vs brute-force):")
for n in range(1, 6):
    bt_count, _ = count_queens_backtrack(n)
    bf_count = count_queens_bruteforce(n)
    match = "✓" if bt_count == bf_count else "✗"
    print(f"N={n}: backtrack={bt_count}, brute-force={bf_count} {match}")

print("\n" + "=" * 50)
print("SOLUTION COUNTS (N=1 to N=8):")
print("=" * 50)

for n in range(1, 9):
    count, solutions = count_queens_backtrack(n)
    formula_match = "✓" if count == known_solutions[n] else "✗"
    print(f"N={n}: {count} solutions {formula_match}")

# Display first solution for N=4 and N=8
print("\n" + "=" * 50)
print("FIRST SOLUTION FOR N=4:")
print("=" * 50)
_, sols_4 = count_queens_backtrack(4)
print_board(sols_4[0])

print("=" * 50)
print("FIRST SOLUTION FOR N=8:")
print("=" * 50)
_, sols_8 = count_queens_backtrack(8)
print_board(sols_8[0])
