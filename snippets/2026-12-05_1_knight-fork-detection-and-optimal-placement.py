# Title: Knight Fork Detection and Optimal Placement

# This puzzle finds all squares where a knight can be placed to attack the
# maximum number of pieces on a given board configuration. We also count how many
# squares a knight attacks from each position, and identify "fork" opportunities
# (where a knight attacks multiple valuable pieces). The idea: use knight move
# offsets to generate attacks, then search the board for optimal placement.

def knight_moves(r, c, n):
    """Return list of squares attacked by a knight at (r, c) on an n×n board."""
    offsets = [
        (-2, -1), (-2, 1), (-1, -2), (-1, 2),
        (1, -2), (1, 2), (2, -1), (2, 1)
    ]
    moves = []
    for dr, dc in offsets:
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n:
            moves.append((nr, nc))
    return moves

def count_knight_attack_coverage(n):
    """Count how many squares each knight position can attack."""
    coverage = {}
    for r in range(n):
        for c in range(n):
            coverage[(r, c)] = len(knight_moves(r, c, n))
    return coverage

def find_knight_forks(board, n):
    """
    Given a board with pieces marked as True, find knight positions
    that attack the most pieces (forks).
    """
    best_count = 0
    best_positions = []
    
    for r in range(n):
        for c in range(n):
            attacked = knight_moves(r, c, n)
            count = sum(1 for ar, ac in attacked if board[ar][ac])
            if count > best_count:
                best_count = count
                best_positions = [(r, c)]
            elif count == best_count and count > 0:
                best_positions.append((r, c))
    
    return best_positions, best_count

def draw_board(n, pieces=None, knight_pos=None, attacks=None):
    """Draw an ASCII board with pieces and knight attacks."""
    if pieces is None:
        pieces = [[False] * n for _ in range(n)]
    if attacks is None:
        attacks = set()
    
    for r in range(n):
        row = ""
        for c in range(n):
            if knight_pos == (r, c):
                row += " N "
            elif (r, c) in attacks:
                row += " * "
            elif pieces[r][c]:
                row += " P "
            else:
                row += " . "
        print(row)
    print()

# Test: knight coverage heatmap
n = 8
coverage = count_knight_attack_coverage(n)

print("=== Knight Attack Coverage on 8×8 Board ===")
print("Squares each position attacks:\n")
for r in range(n):
    row = ""
    for c in range(n):
        row += f"{coverage[(r, c)]} "
    print(row)
print()

# Test: fork detection on a sample board
print("=== Fork Detection Example ===")
board = [[False] * 8 for _ in range(8)]
# Place some pieces
pieces_pos = [(2, 3), (2, 5), (4, 4), (5, 2), (5, 6)]
for r, c in pieces_pos:
    board[r][c] = True

best_knights, max_attacks = find_knight_forks(board, 8)
print(f"Pieces at: {pieces_pos}")
print(f"Best fork positions (attacking {max_attacks} pieces):")
for kr, kc in best_knights[:3]:  # Show top 3
    print(f"  Knight at ({kr}, {kc}) attacks {max_attacks} pieces")
    attacks = set(knight_moves(kr, kc, 8))
    draw_board(8, board, (kr, kc), attacks)

# Verify: brute force vs expected for small board
print("=== Verification: Average coverage per square ===")
for test_n in [4, 5, 6, 8]:
    cov = count_knight_attack_coverage(test_n)
    avg = sum(cov.values()) / len(cov)
    print(f"n={test_n}: average squares attacked per position = {avg:.2f}")
