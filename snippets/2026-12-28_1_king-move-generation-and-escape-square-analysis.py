# Title: King Move Generation and Escape Square Analysis

# This puzzle generates all legal king moves from any position and analyzes
# escape squares. A king can move one square in any direction (8 directions).
# We generate moves, validate they're on the board, then analyze which squares
# provide escape routes from threats. The solution uses direction vectors
# and validates against brute-force enumeration for correctness.

def king_moves(row, col, board_size=8):
    """Generate all legal king moves from (row, col) on an 8x8 board."""
    moves = []
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]
    for dr, dc in directions:
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < board_size and 0 <= new_col < board_size:
            moves.append((new_row, new_col))
    return moves

def king_moves_brute_force(row, col, board_size=8):
    """Brute force: check all 64 squares."""
    moves = []
    for r in range(board_size):
        for c in range(board_size):
            if (abs(r - row) <= 1 and abs(c - col) <= 1 and 
                (r != row or c != col)):
                moves.append((r, c))
    return sorted(moves)

def escape_squares(threatened_by, board_size=8):
    """Find all squares not attacked by any piece in threatened_by list."""
    attacked = set()
    for row, col in threatened_by:
        moves = set(king_moves(row, col, board_size))
        attacked.update(moves)
        attacked.add((row, col))
    
    all_squares = {(r, c) for r in range(board_size) for c in range(board_size)}
    return sorted(all_squares - attacked)

def draw_board(board_size=8, king_pos=None, moves=None, threatened_by=None):
    """Draw a text representation of the board."""
    board = [['.' for _ in range(board_size)] for _ in range(board_size)]
    
    if threatened_by:
        for r, c in threatened_by:
            board[r][c] = 'X'
    
    if moves:
        for r, c in moves:
            if board[r][c] == '.':
                board[r][c] = '*'
    
    if king_pos:
        board[king_pos[0]][king_pos[1]] = 'K'
    
    print("  " + " ".join(str(i) for i in range(board_size)))
    for i, row in enumerate(board):
        print(f"{i} " + " ".join(row))
    print()

# Test 1: Verify king moves match brute force for corner
print("=== Test 1: Corner Position (0, 0) ===")
moves_formula = sorted(king_moves(0, 0))
moves_brute = king_moves_brute_force(0, 0)
print(f"Formula:    {moves_formula}")
print(f"Brute force: {moves_brute}")
print(f"Match: {moves_formula == moves_brute}\n")

# Test 2: Verify king moves for center
print("=== Test 2: Center Position (4, 4) ===")
moves_formula = sorted(king_moves(4, 4))
moves_brute = king_moves_brute_force(4, 4)
print(f"Formula:    {moves_formula}")
print(f"Brute force: {moves_brute}")
print(f"Match: {moves_formula == moves_brute}")
print(f"Count: {len(moves_formula)} moves\n")

# Test 3: Visualize king moves
print("=== Test 3: King at (3, 3) ===")
king_pos = (3, 3)
moves = king_moves(*king_pos)
draw_board(king_pos=king_pos, moves=moves)

# Test 4: Escape squares analysis
print("=== Test 4: Escape Squares (King attacked by 2 pieces) ===")
threatened_by = [(2, 2), (5, 5)]
escapes = escape_squares(threatened_by)
print(f"Enemy pieces at: {threatened_by}")
print(f"Safe squares: {len(escapes)}")
draw_board(threatened_by=threatened_by, moves=escapes)

# Test 5: Edge case - surrounded (no escapes in corner trap)
print("=== Test 5: King Trapped in Corner ===")
threatened_by = [(0, 1), (1, 0), (1, 1)]
escapes = escape_squares(threatened_by)
print(f"Threatening pieces: {threatened_by}")
print(f"Escape squares available: {len(escapes)}")
if len(escapes) == 0:
    print("King is trapped!\n")
else:
    print(f"Safe moves: {escapes}\n")
    draw_board(threatened_by=threatened_by, moves=escapes)
