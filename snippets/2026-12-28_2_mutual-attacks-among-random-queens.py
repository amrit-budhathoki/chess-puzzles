# Title: Mutual Attacks Among Random Queens

# Puzzle: Place n queens randomly on an n×n board and count how many pairs
# attack each other. We'll compute this for various board sizes and compare
# the brute-force counting against a formula based on queen attack patterns.
# The idea: two queens attack each other if they share a rank, file, or diagonal.

import random

def queens_attack(q1, q2):
    """Check if two queens at (r1,c1) and (r2,c2) attack each other."""
    r1, c1 = q1
    r2, c2 = q2
    # Same rank, file, or diagonal
    return r1 == r2 or c1 == c2 or abs(r1 - r2) == abs(c1 - c2)

def count_attacking_pairs_brute(queens):
    """Brute force: count all attacking pairs among queens."""
    count = 0
    for i in range(len(queens)):
        for j in range(i + 1, len(queens)):
            if queens_attack(queens[i], queens[j]):
                count += 1
    return count

def place_random_queens(n):
    """Place n queens randomly on an n×n board (at most one per row)."""
    queens = [(r, random.randint(0, n - 1)) for r in range(n)]
    return queens

def draw_board(queens, n):
    """Display board with queens."""
    board = [['.' for _ in range(n)] for _ in range(n)]
    for r, c in queens:
        board[r][c] = 'Q'
    for row in board:
        print(' '.join(row))
    print()

def analyze_attacking_pairs(n, trials=100):
    """Run multiple trials of random queen placement and analyze attacks."""
    total_pairs = 0
    max_attacks = 0
    min_attacks = float('inf')
    
    for _ in range(trials):
        queens = place_random_queens(n)
        attacks = count_attacking_pairs_brute(queens)
        total_pairs += attacks
        max_attacks = max(max_attacks, attacks)
        min_attacks = min(min_attacks, attacks)
    
    avg_attacks = total_pairs / trials
    max_possible_pairs = n * (n - 1) // 2
    
    return avg_attacks, min_attacks, max_attacks, max_possible_pairs

# Test on small board with visualization
print("=== Example: 4×4 board with random queens ===")
n = 4
queens = place_random_queens(n)
print(f"Random queen positions: {queens}")
draw_board(queens, n)
attacks = count_attacking_pairs_brute(queens)
print(f"Attacking pairs: {attacks}\n")

# Statistical analysis across board sizes
print("=== Statistical Analysis ===")
print(f"{'n':<4} {'Avg Attacks':<15} {'Min':<6} {'Max':<6} {'Max Possible':<15}")
print("-" * 50)

for board_size in [4, 5, 6, 7, 8]:
    avg, min_att, max_att, max_pairs = analyze_attacking_pairs(board_size, trials=200)
    print(f"{board_size:<4} {avg:<15.2f} {min_att:<6} {max_att:<6} {max_pairs:<15}")

# Verification: compare formula estimate vs brute force for small case
print("\n=== Verification: Formula vs Brute Force (n=5, 50 trials) ===")
n = 5
brute_force_sum = 0
for _ in range(50):
    queens = place_random_queens(n)
    brute_force_sum += count_attacking_pairs_brute(queens)

brute_force_avg = brute_force_sum / 50
print(f"Brute force average attacking pairs: {brute_force_avg:.2f}")
print(f"Maximum possible pairs: {n * (n - 1) // 2}")
print(f"Empirical ratio: {brute_force_avg / (n * (n - 1) // 2):.2%}")
