# Title: Check Detection with Direction Rays and Piece Attacks

# Puzzle: Given a chess position, determine if the king is in check by scanning
# attack rays in all 8 directions (4 orthogonal for rooks/queens, 4 diagonal for
# bishops/queens) and checking knight moves. Solution uses directional ray-casting
# from the king position, stopping at the first piece in each direction.

def board_to_string(board):
    """Display 8x8 board with coordinates."""
    print("  a b c d e f g h")
    for r in range(7, -1, -1):
        print(f"{r+1} ", end="")
        for c in range(8):
            piece = board[r][c]
            print(piece if piece else ".", end=" ")
        print(f" {r+1}")
    print("  a b c d e f g h\n")

def find_king(board, color):
    """Find king position (color: 'w' or 'b')."""
    target = 'K' if color == 'w' else 'k'
    for r in range(8):
        for c in range(8):
            if board[r][c] == target:
                return (r, c)
    return None

def is_valid(r, c):
    return 0 <= r < 8 and 0 <= c < 8

def is_enemy(piece, friendly_color):
    """Check if piece belongs to opponent."""
    if not piece:
        return False
    piece_color = 'w' if piece.isupper() else 'b'
    return piece_color != friendly_color

def is_in_check(board, friendly_color):
    """
    Detect if king of friendly_color is in check.
    - Scan 4 orthogonal directions for rook/queen attacks
    - Scan 4 diagonal directions for bishop/queen attacks
    - Check 8 knight move squares
    """
    king_pos = find_king(board, friendly_color)
    if not king_pos:
        return False
    
    kr, kc = king_pos
    
    # Orthogonal directions: up, down, left, right
    orthogonal = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    orthogonal_attackers = {'R', 'r', 'Q', 'q'}
    
    for dr, dc in orthogonal:
        r, c = kr + dr, kc + dc
        while is_valid(r, c):
            piece = board[r][c]
            if piece:
                if is_enemy(piece, friendly_color) and piece.upper() in orthogonal_attackers:
                    return True
                break
            r, c = r + dr, c + dc
    
    # Diagonal directions
    diagonal = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    diagonal_attackers = {'B', 'b', 'Q', 'q'}
    
    for dr, dc in diagonal:
        r, c = kr + dr, kc + dc
        while is_valid(r, c):
            piece = board[r][c]
            if piece:
                if is_enemy(piece, friendly_color) and piece.upper() in diagonal_attackers:
                    return True
                break
            r, c = r + dr, c + dc
    
    # Knight attacks: 8 possible knight moves
    knight_moves = [(-2,-1), (-2,1), (-1,-2), (-1,2), (1,-2), (1,2), (2,-1), (2,1)]
    for dr, dc in knight_moves:
        r, c = kr + dr, kc + dc
        if is_valid(r, c):
            piece = board[r][c]
            if is_enemy(piece, friendly_color) and piece.upper() == 'N':
                return True
    
    # Pawn attacks (1 square diagonally forward from enemy perspective)
    if friendly_color == 'w':
        pawn_dirs = [(-1, -1), (-1, 1)]  # Black pawns attack downward
        enemy_pawn = 'p'
    else:
        pawn_dirs = [(1, -1), (1, 1)]  # White pawns attack upward
        enemy_pawn = 'P'
    
    for dr, dc in pawn_dirs:
        r, c = kr + dr, kc + dc
        if is_valid(r, c) and board[r][c] == enemy_pawn:
            return True
    
    return False

# Test cases
print("=" * 50)
print("TEST 1: White king in check from black rook")
print("=" * 50)
board1 = [['.' for _ in range(8)] for _ in range(8)]
board1[4][4] = 'K'  # White king at e5
board1[4][0] = 'r'  # Black rook at a5
board_to_string(board1)
result1 = is_in_check(board1, 'w')
print(f"White in check: {result1} (expected: True)\n")

print("=" * 50)
print("TEST 2: White king NOT in check (blocked)")
print("=" * 50)
board2 = [['.' for _ in range(8)] for _ in range(8)]
board2[4][4] = 'K'  # White king at e5
board2[4][2] = 'P'  # White pawn blocking at c5
board2[4][0] = 'r'  # Black rook at a5
board_to_string(board2)
result2 = is_in_check(board2, 'w')
print(f"White in check: {result2} (expected: False)\n")

print("=" * 50)
print("TEST 3: White king in check from knight")
print("=" * 50)
board3 = [['.' for _ in range(8)] for _ in range(8)]
board3[4][4] = 'K'  # White king at e5
board3[6][5] = 'n'  # Black knight at f7
board_to_string(board3)
result3 = is_in_check(board3, 'w')
print(f"White in check: {result3} (expected: True)\n")

print("=" * 50)
print("TEST 4: Black king in check from pawn")
print("=" * 50)
board4 = [['.' for _ in range(8)] for _ in range(8)]
board4[3][3] = 'k'  # Black king at d4
board4[4][2] = 'P'  # White pawn at c5
board_to_string(board4)
result4 = is_in_check(board4, 'b')
print(f"Black in check: {result4} (expected: True)\n")
