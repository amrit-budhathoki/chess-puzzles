# Title: King and Knight Move Generation with Escape Analysis

# This program generates all legal moves for a king and knight from given positions,
# then analyzes how many escape squares remain when under attack.
# We use direction vectors for the king and L-shaped offsets for the knight,
# then validate that destination squares are on the board.

def king_moves(row, col):
    """Generate all legal king moves from (row, col) on an 8x8 board."""
    moves = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr, nc = row + dr, col + dc
            if 0 <= nr < 8 and 0 <= nc < 8:
                moves.append((nr, nc))
    return moves

def knight_moves(row, col):
    """Generate all legal knight moves from (row, col) on an 8x8 board."""
    moves = []
    offsets = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
               (1, -2), (1, 2), (2, -1), (2, 1)]
    for dr, dc in offsets:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 8 and 0 <= nc < 8:
            moves.append((nr, nc))
    return moves

def square_to_notation(row, col):
    """Convert (row, col) to chess notation (e.g., e4)."""
    return chr(ord('a') + col) + str(8 - row)

def draw_board(pieces):
    """Draw an 8x8 board with marked pieces."""
    for row in range(8):
        line = ""
        for col in range(8):
            if (row, col) in pieces:
                line += pieces[(row, col)] + " "
            else:
                line += ". "
        print(f"{8 - row} {line}")
    print("  a b c d e f g h")

def analyze_piece(piece_type, row, col):
    """Analyze moves and escape squares for a piece."""
    if piece_type == "king":
        moves = king_moves(row, col)
    else:  # knight
        moves = knight_moves(row, col)
    
    print(f"\n{piece_type.upper()} at {square_to_notation(row, col)}:")
    print(f"  Legal moves: {len(moves)}")
    print(f"  Destinations: {', '.join(square_to_notation(r, c) for r, c in moves)}")
    
    # Simulate attackers at corners; count squares not under attack
    attackers = [(0, 0), (0, 7), (7, 0), (7, 7)]
    safe_count = 0
    for dest_row, dest_col in moves:
        # Simple check: destination not occupied by attacker
        if (dest_row, dest_col) not in attackers:
            safe_count += 1
    
    print(f"  Escape squares (avoiding corners): {safe_count}/{len(moves)}")
    
    # Visualize
    board = {}
    board[(row, col)] = "P"
    for dest_row, dest_col in moves:
        board[(dest_row, dest_col)] = "*"
    for ar, ac in attackers:
        board[(ar, ac)] = "X"
    
    draw_board(board)

# Test cases
print("=" * 50)
print("KING MOVE ANALYSIS")
print("=" * 50)

# King in center
analyze_piece("king", 4, 4)

# King in corner
analyze_piece("king", 0, 0)

print("\n" + "=" * 50)
print("KNIGHT MOVE ANALYSIS")
print("=" * 50)

# Knight in center
analyze_piece("knight", 4, 4)

# Knight in corner
analyze_piece("knight", 0, 0)

# Verification: brute force count vs formula
print("\n" + "=" * 50)
print("VERIFICATION: Move counts across board")
print("=" * 50)

king_counts = []
knight_counts = []
for row in range(8):
    for col in range(8):
        king_counts.append(len(king_moves(row, col)))
        knight_counts.append(len(knight_moves(row, col)))

print(f"King moves per square (min, max, avg): {min(king_counts)}, {max(king_counts)}, {sum(king_counts)//64}")
print(f"Knight moves per square (min, max, avg): {min(knight_counts)}, {max(knight_counts)}, {sum(knight_counts)//64}")
print(f"Total king moves possible: {sum(king_counts)}")
print(f"Total knight moves possible: {sum(knight_counts)}")
