# Title: N-Queens Backtracking Solver with Solution Counting

# The N-Queens problem: place N queens on an NxN board so no two attack each other.
# Solution uses backtracking: place queens row by row, check column and diagonal constraints.
# For each row, try each column; if valid, recurse. If we reach row N, we found a solution.
# We verify by comparing backtracking count against brute-force permutation check for small N.

def is_safe(board, row, col):
    """Check if placing a queen at (row, col) is safe."""
    # Check column
    for i in range(row):
        if board[i] == col:
            return False
    # Check diagonals
    for i in range(row):
        if abs(board[i] - col) == abs(i - row):
            return False
    return True

def backtrack_queens(board, row, n):
    """Backtrack to place queens. board[i] = column of queen in row i."""
    if row == n:
        return 1  # Found one solution
    
    count = 0
    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            count += backtrack_queens(board, row + 1, n)
            board[row] = -1
    
    return count

def solve_n_queens(n):
    """Solve N-Queens and return number of solutions."""
    board = [-1] * n
    return backtrack_queens(board, 0, n)

def brute_force_queens(n):
    """Brute force: check all permutations of columns."""
    from itertools import permutations
    count = 0
    for perm in permutations(range(n)):
        valid = True
        for i in range(n):
            for j in range(i + 1, n):
                if abs(perm[i] - perm[j]) == abs(i - j):
                    valid = False
                    break
            if not valid:
                break
        if valid:
            count += 1
    return count

def print_board(board):
    """Print a single board configuration."""
    n = len(board)
    for row in range(n):
        line = ""
        for col in range(n):
            if board[row] == col:
                line += "Q "
            else:
                line += ". "
        print(line)
    print()

def find_one_solution(n):
    """Find and display one solution."""
    board = [-1] * n
    
    def backtrack(row):
        if row == n:
            return True
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                if backtrack(row + 1):
                    return True
                board[row] = -1
        return False
    
    if backtrack(0):
        return board
    return None

# Test for small values
print("N-Queens Solution Counter\n")
print("Verification (Backtracking vs Brute Force):")
for n in range(1, 9):
    bt = solve_n_queens(n)
    if n <= 7:
        bf = brute_force_queens(n)
        match = "✓" if bt == bf else "✗"
        print(f"N={n}: Backtracking={bt}, Brute Force={bf} {match}")
    else:
        print(f"N={n}: Backtracking={bt}")

print("\nOne solution for N=8:")
solution = find_one_solution(8)
if solution:
    print_board(solution)

print("One solution for N=4:")
solution = find_one_solution(4)
if solution:
    print_board(solution)
