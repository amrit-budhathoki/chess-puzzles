# Title: Eight Queens via Simulated Annealing with Temperature Decay

# The eight queens puzzle asks to place 8 queens on an 8x8 chessboard such that no two queens
# attack each other. This solution uses simulated annealing: start with random placement,
# evaluate conflicts, and probabilistically accept moves that increase or maintain quality.
# Temperature gradually decreases, reducing acceptance of bad moves over time.

import random
import math

def count_conflicts(board):
    """Count attacking pairs of queens. board[i] = column of queen in row i."""
    conflicts = 0
    for i in range(len(board)):
        for j in range(i + 1, len(board)):
            # Same column
            if board[i] == board[j]:
                conflicts += 1
            # Same diagonal
            elif abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1
    return conflicts

def simulated_annealing(n=8, max_iterations=10000, initial_temp=10.0, cooling_rate=0.995):
    """Solve n-queens using simulated annealing."""
    # Start with random placement (one queen per row)
    board = list(range(n))
    random.shuffle(board)
    
    best_board = board[:]
    best_conflicts = count_conflicts(board)
    
    temp = initial_temp
    
    for iteration in range(max_iterations):
        # Random move: swap two columns
        i, j = random.sample(range(n), 2)
        board[i], board[j] = board[j], board[i]
        
        new_conflicts = count_conflicts(board)
        delta = new_conflicts - best_conflicts
        
        # Metropolis criterion: accept if better, or with probability exp(-delta/temp)
        if delta < 0 or random.random() < math.exp(-delta / temp):
            best_conflicts = new_conflicts
            best_board = board[:]
            
            if best_conflicts == 0:
                return best_board, iteration + 1
        else:
            # Revert move if rejected
            board[i], board[j] = board[j], board[i]
        
        temp *= cooling_rate
    
    return best_board, max_iterations

def print_board(board):
    """Print the board with queens marked as Q."""
    n = len(board)
    for i in range(n):
        row = ['.' for _ in range(n)]
        row[board[i]] = 'Q'
        print('  ' + ' '.join(row))

def solve_with_restarts(n=8, max_restarts=100):
    """Try solving with random restarts until a solution is found."""
    for attempt in range(max_restarts):
        solution, iterations = simulated_annealing(n, max_iterations=5000)
        conflicts = count_conflicts(solution)
        
        if conflicts == 0:
            return solution, attempt + 1
    
    return None, max_restarts

# Solve the 8-queens puzzle
print("Eight Queens Puzzle - Simulated Annealing with Random Restarts")
print("=" * 60)

solution, num_attempts = solve_with_restarts(8)

if solution:
    print(f"\nSolution found in {num_attempts} attempt(s)!")
    print(f"Final conflicts: {count_conflicts(solution)}")
    print("\nBoard:")
    print_board(solution)
    print("\nQueen positions (row, col):")
    for row, col in enumerate(solution):
        print(f"  Row {row}: Column {col}")
else:
    print("Failed to find solution within restart limit.")

# Verify the solution
if solution:
    conflicts = count_conflicts(solution)
    print(f"\nVerification: {conflicts} conflicts (should be 0)")
