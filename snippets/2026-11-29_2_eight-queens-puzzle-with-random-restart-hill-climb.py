# Title: Eight Queens Puzzle with Random Restart Hill Climbing

# The eight queens puzzle asks to place 8 queens on a chessboard so none attack each other.
# This solution uses random restart hill climbing: generate random placements, then repeatedly
# move queens to reduce conflicts until a solution is found or we restart.
# Hill climbing explores locally by moving one queen at a time to its best row position.

import random

def conflicts(board):
    """Count total pairwise conflicts on the board."""
    count = 0
    for i in range(8):
        for j in range(i + 1, 8):
            col_i, col_j = board[i], board[j]
            if col_j == col_i:
                count += 1
            elif abs(col_i - col_j) == abs(i - j):
                count += 1
    return count

def row_conflicts(board, row, col):
    """Count conflicts if queen at 'row' is placed in 'col'."""
    count = 0
    original_col = board[row]
    board[row] = col
    for other_row in range(8):
        if other_row != row:
            if board[other_row] == col:
                count += 1
            elif abs(board[other_row] - col) == abs(other_row - row):
                count += 1
    board[row] = original_col
    return count

def hill_climb(board):
    """Hill climb from current board state until local optimum."""
    while True:
        current_conflicts = conflicts(board)
        if current_conflicts == 0:
            return True
        
        improved = False
        for row in range(8):
            best_col = board[row]
            best_cost = row_conflicts(board, row, best_col)
            
            for col in range(8):
                if col != board[row]:
                    cost = row_conflicts(board, row, col)
                    if cost < best_cost:
                        best_cost = cost
                        best_col = col
                        improved = True
            
            board[row] = best_col
        
        if not improved:
            return False

def random_restart_solve(max_restarts=1000):
    """Solve eight queens with random restarts and hill climbing."""
    for attempt in range(max_restarts):
        board = [random.randint(0, 7) for _ in range(8)]
        if hill_climb(board):
            return board, attempt + 1
    return None, max_restarts

def print_board(board):
    """Print board in ASCII art."""
    for row in range(8):
        line = ""
        for col in range(8):
            if board[row] == col:
                line += "Q "
            else:
                line += ". "
        print(line)
    print()

def verify_solution(board):
    """Verify no two queens attack each other."""
    if len(board) != 8:
        return False
    for i in range(8):
        for j in range(i + 1, 8):
            if board[i] == board[j]:
                return False
            if abs(board[i] - board[j]) == abs(i - j):
                return False
    return True

random.seed(42)
solution, restarts = random_restart_solve()

if solution:
    print(f"Solution found in {restarts} restart(s)!\n")
    print_board(solution)
    print(f"Verification: {verify_solution(solution)}")
    print(f"Conflicts: {conflicts(solution)}")
else:
    print("No solution found within restart limit.")
