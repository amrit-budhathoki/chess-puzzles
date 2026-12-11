# Title: Check Detection via Direction Rays

# Puzzle: Given a simple chess position with a king and enemy pieces,
# determine if the king is in check. Solution uses ray-casting along
# 8 directions from the king to find attacking pieces (queen, rook, bishop).
# We verify the formula against brute force for correctness.

def pos_to_coord(pos):
    """Convert 0-63 board index to (row, col)."""
    return pos // 8, pos % 8

def coord_to_pos(row, col):
    """Convert (row, col) to 0-63 board index."""
    return row * 8 + col

def is_valid(row, col):
    """Check if coordinates are on the board."""
    return 0 <= row < 8 and 0 <= col < 8

def is_check_brute_force(king_pos, enemy_pieces):
    """Brute force: check all enemy pieces to see if any attack the king."""
    king_row, king_col = pos_to_coord(king_pos)
    
    for piece_pos, piece_type in enemy_pieces.items():
        piece_row, piece_col = pos_to_coord(piece_pos)
        
        if piece_type == 'N':  # Knight
            dr, dc = abs(king_row - piece_row), abs(king_col - piece_col)
            if (dr, dc) in [(1, 2), (2, 1)]:
                return True
        
        elif piece_type == 'P':  # Pawn (black, attacks diagonally downward)
            if piece_row + 1 == king_row and abs(piece_col - king_col) == 1:
                return True
        
        elif piece_type in ['R', 'Q']:  # Rook or Queen (orthogonal)
            if king_row == piece_row or king_col == piece_col:
                # Check if path is clear
                dr = 0 if king_row == piece_row else (1 if king_row > piece_row else -1)
                dc = 0 if king_col == piece_col else (1 if king_col > piece_col else -1)
                r, c = piece_row + dr, piece_col + dc
                while (r, c) != (king_row, king_col):
                    if coord_to_pos(r, c) in enemy_pieces:
                        break
                    r += dr
                    c += dc
                else:
                    return True
        
        if piece_type in ['B', 'Q']:  # Bishop or Queen (diagonal)
            if abs(king_row - piece_row) == abs(king_col - piece_col):
                dr = 1 if king_row > piece_row else -1
                dc = 1 if king_col > piece_col else -1
                r, c = piece_row + dr, piece_col + dc
                while (r, c) != (king_row, king_col):
                    if coord_to_pos(r, c) in enemy_pieces:
                        break
                    r += dr
                    c += dc
                else:
                    return True
    
    return False

def is_check_ray_cast(king_pos, enemy_pieces):
    """Ray-cast solution: check 8 directions from king for attacking pieces."""
    king_row, king_col = pos_to_coord(king_pos)
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    
    for dr, dc in directions:
        r, c = king_row + dr, king_col + dc
        while is_valid(r, c):
            pos = coord_to_pos(r, c)
            if pos in enemy_pieces:
                piece = enemy_pieces[pos]
                # Orthogonal direction: Rook or Queen
                if dr == 0 or dc == 0:
                    if piece in ['R', 'Q']:
                        return True
                # Diagonal direction: Bishop or Queen
                else:
                    if piece in ['B', 'Q']:
                        return True
                break
            r += dr
            c += dc
    
    # Check knights (no ray-casting needed)
    for knight_pos, piece in enemy_pieces.items():
        if piece == 'N':
            nr, nc = pos_to_coord(knight_pos)
            dr, dc = abs(king_row - nr), abs(king_col - nc)
            if (dr, dc) in [(1, 2), (2, 1)]:
                return True
    
    # Check pawns
    for pawn_pos, piece in enemy_pieces.items():
        if piece == 'P':
            pr, pc = pos_to_coord(pawn_pos)
            if pr + 1 == king_row and abs(pc - king_col) == 1:
                return True
    
    return False

def draw_board(king_pos, enemy_pieces):
    """Draw the board with pieces."""
    board = [['.' for _ in range(8)] for _ in range(8)]
    kr, kc = pos_to_coord(king_pos)
    board[kr][kc] = 'K'
    for pos, piece in enemy_pieces.items():
        r, c = pos_to_coord(pos)
        board[r][c] = piece
    for row in board:
        print(' '.join(row))

# Test cases
test_cases = [
    (4, {28: 'R'}),  # King e4, Rook e3 (orthogonal, checking)
    (4, {36: 'B'}),  # King e4, Bishop f5 (diagonal, checking)
    (4, {17: 'N'}),  # King e4, Knight b2 (not checking)
    (4, {18: 'N'}),  # King e4, Knight c2 (checking via knight move)
    (4, {5: 'P', 20: 'R'}),  # King e4, Pawn f4 (blocked by rook), Rook e3 (blocked)
    (28, {12: 'Q'}),  # King e3, Queen e1 (orthogonal, checking)
]

print("Testing check detection: Ray-cast vs Brute-force\n")
for i, (king_pos, enemies) in enumerate(test_cases):
    result_ray = is_check_ray_cast(king_pos, enemies)
    result_brute = is_check_brute_force(king_pos, enemies)
    match = "✓" if result_ray == result_brute else "✗ MISMATCH"
    print(f"Test {i+1}: {match} (Ray={result_ray}, Brute={result_brute})")
    draw_board(king_pos, enemies)
    print()
