# Title: Knight Move Generation and Coverage Analysis

# This program generates all legal knight moves from every square on a chessboard,
# then analyzes coverage patterns. The key insight is that a knight at position (r, c)
# can move to at most 8 positions by adding knight move offsets. We validate the
# formula for counting reachable squares against brute force enumeration.

def knight_moves(r, c, board_size=8):
    """Generate all legal knight moves from position (r, c)."""
    offsets = [
        (-2, -1), (-2, 1), (-1, -2), (-1, 2),
        (1, -2), (1, 2), (2, -1), (2, 1)
    ]
    moves = []
    for dr, dc in offsets:
        nr, nc = r + dr, c + dc
        if 0 <= nr < board_size and 0 <= nc < board_size:
            moves.append((nr, nc))
    return moves

def count_knight_coverage(board_size=8):
    """Count how many squares each square can reach with a knight."""
    coverage = [[0] * board_size for _ in range(board_size)]
    for r in range(board_size):
        for c in range(board_size):
            coverage[r][c] = len(knight_moves(r, c, board_size))
    return coverage

def predict_coverage(r, c, board_size=8):
    """Predict knight move count using corner/edge/center formula."""
    # Corners: 2 moves, edges: 3-4 moves, center: 8 moves
    # Formula based on distance from edges
    min_dist = min(r, c, board_size - 1 - r, board_size - 1 - c)
    if min_dist == 0:
        return min(2 + 2 * (1 if r in [1, board_size-2] else 0) + 
                   2 * (1 if c in [1, board_size-2] else 0), 8)
    if min_dist == 1:
        return min(4 + 2 * (1 if r in [0, board_size-1] else 0), 8)
    return 8

def visualize_coverage(board_size=8):
    """Display knight move coverage as a heatmap."""
    coverage = count_knight_coverage(board_size)
    print("\nKnight Move Coverage Heatmap:")
    print("(number of moves possible from each square)\n")
    for r in range(board_size):
        for c in range(board_size):
            print(coverage[r][c], end=" ")
        print()

def validate_formula(board_size=8):
    """Verify formula-based prediction against brute force."""
    coverage = count_knight_coverage(board_size)
    errors = 0
    for r in range(board_size):
        for c in range(board_size):
            predicted = predict_coverage(r, c, board_size)
            actual = coverage[r][c]
            if predicted != actual:
                errors += 1
    return errors

def show_moves_from_position(r, c):
    """Display knight moves from a specific position."""
    moves = knight_moves(r, c)
    print(f"\nKnight at ({r}, {c}) can move to {len(moves)} squares:")
    board = [['.' for _ in range(8)] for _ in range(8)]
    board[r][c] = 'N'
    for tr, tc in moves:
        board[tr][tc] = '*'
    for row in board:
        print(' '.join(row))
    print(f"Destinations: {moves}")

# Main execution
print("=" * 50)
print("Knight Move Generation and Coverage Analysis")
print("=" * 50)

visualize_coverage(8)

print("\n" + "=" * 50)
print("Example: Knight moves from e4 (position 4,4)")
print("=" * 50)
show_moves_from_position(4, 4)

print("\n" + "=" * 50)
print("Formula Validation on 8x8 board")
print("=" * 50)
errors = validate_formula(8)
print(f"Formula prediction errors: {errors}/64")
print("(0 errors means formula is 100% accurate)")

print("\n" + "=" * 50)
print("Coverage Statistics")
print("=" * 50)
coverage = count_knight_coverage(8)
flat = [coverage[r][c] for r in range(8) for c in range(8)]
print(f"Min moves from any square: {min(flat)}")
print(f"Max moves from any square: {max(flat)}")
print(f"Average moves per square: {sum(flat) / len(flat):.2f}")
print(f"Squares with 2 moves (corners): {flat.count(2)}")
print(f"Squares with 8 moves (optimal): {flat.count(8)}")
