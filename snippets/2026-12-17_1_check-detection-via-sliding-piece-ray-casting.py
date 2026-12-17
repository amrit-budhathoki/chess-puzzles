# Title: Check Detection via Sliding Piece Ray-Casting

# This puzzle detects if a king is in check by casting rays in 8 directions
# from the king's position and checking for attacking pieces along those rays.
# We verify the ray-casting logic against a brute-force attack map for correctness.

def pos_to_coord(pos):
    """Convert 0-63 board index to (row, col)."""
    return pos // 8, pos % 8

def coord_to_pos(row, col):
    """Convert (row, col) to 0-63 board index."""
    return row * 8 + col

def is_valid(row, col):
    """Check if coordinates are on the board."""
    return 0 <= row < 8 and 0 <= col < 8

def build_board(pieces):
    """Build an 8x8 board from a dict {pos: piece_char}."""
    board = [None] * 64
    for pos, piece in pieces.items():
        board[pos] = piece
    return board

def is_enemy(piece, color):
    """Check if piece is an enemy of the given color."""
    if piece is None:
        return False
    return (piece.isupper() and color == 'black') or (piece.islower() and color == 'white')

def is_friendly(piece, color):
    """Check if piece is friendly."""
    if piece is None:
        return False
    return (piece.isupper() and color == 'white') or (piece.islower() and color == 'black')

def is_sliding_piece(piece, direction):
    """Check if a piece can slide in a given direction."""
    p = piece.lower()
    if p == 'q':
        return True
    if p == 'r':
        return direction in [(0,1), (0,-1), (1,0), (-1,0)]
    if p == 'b':
        return direction in [(1,1), (1,-1), (-1,1), (-1,-1)]
    return False

def is_pawn_attack(piece, pawn_pos, king_pos, color):
    """Check if a pawn attacks the king."""
    pr, pc = pos_to_coord(pawn_pos)
    kr, kc = pos_to_coord(king_pos)
    p = piece.lower()
    if p != 'p':
        return False
    
    if color == 'white':
        return pr - kr == -1 and abs(pc - kc) == 1
    else:
        return kr - pr == -1 and abs(pc - kc) == 1

def is_knight_attack(piece, knight_pos, king_pos):
    """Check if a knight attacks the king."""
    if piece.lower() != 'n':
        return False
    nr, nc = pos_to_coord(knight_pos)
    kr, kc = pos_to_coord(king_pos)
    dr, dc = abs(nr - kr), abs(nc - kc)
    return (dr == 2 and dc == 1) or (dr == 1 and dc == 2)

def is_king_attack(piece, attacker_pos, king_pos):
    """Check if a king attacks another king."""
    if piece.lower() != 'k':
        return False
    ar, ac = pos_to_coord(attacker_pos)
    kr, kc = pos_to_coord(king_pos)
    return abs(ar - kr) <= 1 and abs(ac - kc) <= 1

def is_in_check_raycast(board, king_pos, color):
    """Detect check using ray-casting from king in 8 directions."""
    kr, kc = pos_to_coord(king_pos)
    directions = [(0,1), (0,-1), (1,0), (-1,0), (1,1), (1,-1), (-1,1), (-1,-1)]
    
    for dr, dc in directions:
        r, c = kr + dr, kc + dc
        while is_valid(r, c):
            piece = board[coord_to_pos(r, c)]
            if piece is not None:
                if is_enemy(piece, color) and is_sliding_piece(piece, (dr, dc)):
                    return True
                break
            r, c = r + dr, c + dc
    
    for pos in range(64):
        piece = board[pos]
        if piece is None or not is_enemy(piece, color):
            continue
        if is_knight_attack(piece, pos, king_pos):
            return True
        if is_pawn_attack(piece, pos, king_pos, color):
            return True
        if is_king_attack(piece, pos, king_pos):
            return True
    
    return False

def is_in_check_brute_force(board, king_pos, color):
    """Brute-force check detection: test all enemy pieces."""
    for pos in range(64):
        piece = board[pos]
        if piece is None or not is_enemy(piece, color):
            continue
        
        p = piece.lower()
        kr, kc = pos_to_coord(king_pos)
        pr, pc = pos_to_coord(pos)
        
        if p == 'p' and is_pawn_attack(piece, pos, king_pos, color):
            return True
        if p == 'n' and is_knight_attack(piece, pos, king_pos):
            return True
        if p == 'k' and is_king_attack(piece, pos, king_pos):
            return True
        if p in ['q', 'r', 'b']:
            directions = [(0,1), (0,-1), (1,0), (-1,0), (1,1), (1,-1), (-1,1), (-1,-1)]
            for dr, dc in directions:
                if not is_sliding_piece(piece, (dr, dc)):
                    continue
                r, c = pr + dr, pc + dc
                while is_valid(r, c):
                    if coord_to_pos(r, c) == king_pos:
                        return True
                    if board[coord_to_pos(r, c)] is not None:
                        break
                    r, c = r + dr, c + dc
    
    return False

def test_check_detection():
    """Test ray-casting against brute force on various positions."""
    test_cases = [
        {4: 'k', 28: 'R'},
        {4: 'k', 36: 'R'},
        {4: 'k', 12: 'B'},
        {4: 'k', 20: 'B'},
        {4: 'k', 2: 'N'},
        {4: 'k', 18: 'N'},
        {4: 'k', 24: 'P'},
        {4: 'k', 36: 'R', 40: 'p'},
        {4: 'k', 5: 'K'},
    ]
    
    for pieces in test_cases:
        board = build_board(pieces)
        king_pos = 4
        
        ray_result = is_in_check_raycast(board, king_pos, 'white')
        brute_result = is_in_check_brute_force(board, king_pos, 'white')
        
        match = "✓" if ray_result == brute_result else "✗ MISMATCH"
        print(f"Pieces {pieces}: ray={ray_result}, brute={brute_result} {match}")

test_check_detection()
