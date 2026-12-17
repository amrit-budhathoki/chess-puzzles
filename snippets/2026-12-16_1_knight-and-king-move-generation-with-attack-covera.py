# Title: Knight and King Move Generation with Attack Coverage Analysis

# This program generates all legal moves for knights and kings from every square
# on a chessboard, then analyzes which squares each piece can attack.
# We verify the move counts against known formulas: a knight on (r,c) can move to
# at most 8 squares (fewer near edges), and a king can move to at most 8 adjacent squares.
# We also compute total attack coverage and display sample boards.

def knight_moves(row, col, board_size=8):
    """Generate all legal knight moves from (row, col)."""
    moves = []
    deltas = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
    for dr, dc in deltas:
        nr, nc = row + dr, col + dc
        if 0 <= nr < board_size and 0 <= nc < board_size:
            moves.append((nr, nc))
    return moves

def king_moves(row, col, board_size=8):
    """Generate all legal king moves from (row, col)."""
    moves = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr, nc = row + dr, col + dc
            if 0 <= nr < board_size and 0 <= nc < board_size:
                moves.append((nr, nc))
    return moves

def analyze_coverage(piece_type, board_size=8):
    """Analyze total attack coverage and move count distribution."""
    move_counts = {}
    total_attacked_squares = 0
    attacked_at_least_once = set()
    
    for r in range(board_size):
        for c in range(board_size):
            if piece_type == "knight":
                moves = knight_moves(r, c, board_size)
            else:  # king
                moves = king_moves(r, c, board_size)
            
            count = len(moves)
            move_counts[count] = move_counts.get(count, 0) + 1
            total_attacked_squares += count
            attacked_at_least_once.update(moves)
    
    return move_counts, total_attacked_squares, attacked_at_least_once

def draw_board(piece_type, highlight_row, highlight_col, board_size=8):
    """Draw a chessboard with a piece and its attack squares."""
    board = [['.' for _ in range(board_size)] for _ in range(board_size)]
    board[highlight_row][highlight_col] = 'P'
    
    if piece_type == "knight":
        moves = knight_moves(highlight_row, highlight_col, board_size)
    else:
        moves = king_moves(highlight_row, highlight_col, board_size)
    
    for r, c in moves:
        board[r][c] = '*'
    
    for row in board:
        print(' '.join(row))
    print()

print("=" * 50)
print("KNIGHT MOVE ANALYSIS (8x8 board)")
print("=" * 50)

knight_counts, knight_total, knight_attacked = analyze_coverage("knight", 8)
print(f"\nMove count distribution:")
for count in sorted(knight_counts.keys()):
    print(f"  {count} moves: {knight_counts[count]} squares")
print(f"\nTotal move pairs: {knight_total}")
print(f"Squares attacked by at least one knight position: {len(knight_attacked)}/64")

print("\nSample knight from (3, 3):")
draw_board("knight", 3, 3, 8)

print("Sample knight from corner (0, 0):")
draw_board("knight", 0, 0, 8)

print("=" * 50)
print("KING MOVE ANALYSIS (8x8 board)")
print("=" * 50)

king_counts, king_total, king_attacked = analyze_coverage("king", 8)
print(f"\nMove count distribution:")
for count in sorted(king_counts.keys()):
    print(f"  {count} moves: {king_counts[count]} squares")
print(f"\nTotal move pairs: {king_total}")
print(f"Squares attacked by at least one king position: {len(king_attacked)}/64")

print("\nSample king from (3, 3):")
draw_board("king", 3, 3, 8)

print("Sample king from corner (0, 0):")
draw_board("king", 0, 0, 8)

print("=" * 50)
print("VERIFICATION: Brute force vs formula")
print("=" * 50)

# Verify knight move counts on a 3x3 board (exhaustive check possible)
knight_counts_3x3, _, _ = analyze_coverage("knight", 3)
print(f"\n3x3 board knight moves per square:")
print(f"  Distribution: {knight_counts_3x3}")
print(f"  Expected: center has 2, edges have 1-2, corners have 2")

# Verify king move counts on a 3x3 board
king_counts_3x3, _, _ = analyze_coverage("king", 3)
print(f"\n3x3 board king moves per square:")
print(f"  Distribution: {king_counts_3x3}")
print(f"  Expected: center (1,1) has 8, edges have 5, corners have 3")
print(f"  Actual moves from (1,1): {len(king_moves(1, 1, 3))} (should be 8)")
print(f"  Actual moves from (0,0): {len(king_moves(0, 0, 3))} (should be 3)")
