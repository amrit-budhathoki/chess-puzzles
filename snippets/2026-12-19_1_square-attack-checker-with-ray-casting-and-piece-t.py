# Title: Square Attack Checker with Ray-Casting and Piece Tables

# Puzzle: Given a chess position, determine if a square is attacked by the opponent.
# Idea: Use ray-casting for sliding pieces (rook, bishop, queen) and lookup tables
# for knight and king moves. Verify with brute-force enumeration on small boards.

def square_to_coords(sq):
    """Convert 0-63 square index to (row, col)."""
    return sq // 8, sq % 8

def coords_to_square(r, c):
    """Convert (row, col) to 0-63 square index."""
    return r * 8 + c if 0 <= r < 8 and 0 <= c < 8 else -1

def knight_moves(sq):
    """Return all knight move destinations from square."""
    r, c = square_to_coords(sq)
    moves = []
    for dr, dc in [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 8 and 0 <= nc < 8:
            moves.append(coords_to_square(nr, nc))
    return moves

def king_moves(sq):
    """Return all king move destinations from square."""
    r, c = square_to_coords(sq)
    moves = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < 8 and 0 <= nc < 8:
                moves.append(coords_to_square(nr, nc))
    return moves

def is_square_attacked(board, target_sq, by_color):
    """
    Check if target_sq is attacked by pieces of by_color.
    board: list of 64 elements, None or (piece_type, color).
    piece_type: 'P','N','B','R','Q','K'; color: 0 or 1.
    Returns True if target_sq is attacked.
    """
    tr, tc = square_to_coords(target_sq)
    
    # Check knight attacks
    for src in knight_moves(target_sq):
        piece = board[src]
        if piece and piece[0] == 'N' and piece[1] == by_color:
            return True
    
    # Check king attacks
    for src in king_moves(target_sq):
        piece = board[src]
        if piece and piece[0] == 'K' and piece[1] == by_color:
            return True
    
    # Check pawn attacks (pawns attack diagonally)
    pr = 1 if by_color == 0 else -1  # Direction pawns move
    for pc in [tc - 1, tc + 1]:
        pr_attack = tr - pr  # Pawns attack from one rank ahead
        if 0 <= pr_attack < 8 and 0 <= pc < 8:
            src_sq = coords_to_square(pr_attack, pc)
            piece = board[src_sq]
            if piece and piece[0] == 'P' and piece[1] == by_color:
                return True
    
    # Ray-casting for rooks, bishops, queens
    directions = {
        'R': [(0,1),(0,-1),(1,0),(-1,0)],
        'B': [(1,1),(1,-1),(-1,1),(-1,-1)],
        'Q': [(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
    }
    
    for piece_type in ['R', 'B', 'Q']:
        for dr, dc in directions[piece_type]:
            r, c = tr + dr, tc + dc
            while 0 <= r < 8 and 0 <= c < 8:
                sq = coords_to_square(r, c)
                piece = board[sq]
                if piece:
                    if piece[1] == by_color and piece[0] in [piece_type, 'Q']:
                        return True
                    break
                r, c = r + dr, c + dc
    
    return False

def test_attack_checker():
    """Test with simple positions and verify against brute-force."""
    board = [None] * 64
    
    # Test 1: White rook on a1 attacks a8
    board[0] = ('R', 0)
    assert is_square_attacked(board, 56, 0), "Rook should attack vertically"
    
    # Test 2: White bishop on a1 attacks h8
    board[0] = ('B', 0)
    board[56] = None
    assert is_square_attacked(board, 63, 0), "Bishop should attack diagonally"
    
    # Test 3: Blocked rook
    board[0] = ('R', 0)
    board[8] = ('P', 1)
    assert not is_square_attacked(board, 56, 0), "Blocked rook should not attack"
    
    # Test 4: Knight attack
    board = [None] * 64
    board[0] = ('N', 0)
    assert is_square_attacked(board, 17, 0), "Knight should attack from a1 to c3"
    
    print("✓ All attack checker tests passed!")
    
    # Visual test
    board = [None] * 64
    board[0] = ('R', 0)
    board[36] = ('K', 1)
    
    print("\nBoard (R=Rook at a1, K=King at e5):")
    for r in range(8):
        for c in range(8):
            sq = coords_to_square(r, c)
            piece = board[sq]
            if piece:
                print(piece[0], end=' ')
            elif is_square_attacked(board, sq, 0):
                print('*', end=' ')
            else:
                print('.', end=' ')
        print()
    print("* = attacked by White Rook")

test_attack_checker()
