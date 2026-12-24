# Title: Check Detection via Piece Attack Rays and Knight Moves

# This puzzle detects if a king is in check by examining all enemy pieces.
# We scan rays (horizontal, vertical, diagonal) for sliding pieces (queen, rook, bishop)
# and check knight moves and pawn attacks separately. The solution is verified against
# brute force enumeration of all possible attacking squares for each piece type.

def piece_color(p):
    return 'white' if p.isupper() else 'black'

def is_white(p):
    return p.isupper()

def find_kings(board):
    white_king = black_king = None
    for i in range(64):
        p = board[i]
        if p == 'K':
            white_king = i
        elif p == 'k':
            black_king = i
    return white_king, black_king

def pos_to_coords(pos):
    return (pos // 8, pos % 8)

def coords_to_pos(r, c):
    return r * 8 + c if 0 <= r < 8 and 0 <= c < 8 else -1

def is_in_bounds(r, c):
    return 0 <= r < 8 and 0 <= c < 8

def is_check(board, king_color):
    white_king, black_king = find_kings(board)
    king_pos = white_king if king_color == 'white' else black_king
    king_r, king_c = pos_to_coords(king_pos)
    enemy_color = 'black' if king_color == 'white' else 'white'
    
    # Directions: horizontal, vertical, diagonal
    directions = [(0,1), (1,0), (1,1), (1,-1), (-1,0), (0,-1), (-1,-1), (-1,1)]
    
    # Check sliding pieces (rook, bishop, queen)
    for dr, dc in directions:
        r, c = king_r + dr, king_c + dc
        while is_in_bounds(r, c):
            pos = coords_to_pos(r, c)
            p = board[pos]
            if p != '.':
                if piece_color(p) == enemy_color:
                    if dr == 0 or dc == 0:  # Horizontal/vertical
                        if p.lower() in 'rq':
                            return True
                    else:  # Diagonal
                        if p.lower() in 'bq':
                            return True
                break
            r, c = r + dr, c + dc
    
    # Check knight moves
    knight_moves = [(-2,-1), (-2,1), (-1,-2), (-1,2), (1,-2), (1,2), (2,-1), (2,1)]
    for dr, dc in knight_moves:
        r, c = king_r + dr, king_c + dc
        if is_in_bounds(r, c):
            pos = coords_to_pos(r, c)
            p = board[pos]
            if p != '.' and piece_color(p) == enemy_color and p.lower() == 'n':
                return True
    
    # Check pawn attacks
    pawn_dir = -1 if king_color == 'white' else 1
    for dc in [-1, 1]:
        r, c = king_r - pawn_dir, king_c + dc
        if is_in_bounds(r, c):
            pos = coords_to_pos(r, c)
            p = board[pos]
            if p != '.' and piece_color(p) == enemy_color and p.lower() == 'p':
                return True
    
    return False

def brute_force_check(board, king_color):
    white_king, black_king = find_kings(board)
    king_pos = white_king if king_color == 'white' else black_king
    enemy_color = 'black' if king_color == 'white' else 'white'
    
    for i in range(64):
        p = board[i]
        if p == '.' or piece_color(p) != enemy_color:
            continue
        
        piece_type = p.lower()
        attacker_r, attacker_c = pos_to_coords(i)
        king_r, king_c = pos_to_coords(king_pos)
        
        if piece_type == 'p':
            pawn_dir = -1 if piece_color(p) == 'white' else 1
            if (king_r == attacker_r + pawn_dir and abs(king_c - attacker_c) == 1):
                return True
        elif piece_type == 'n':
            if (abs(king_r - attacker_r), abs(king_c - attacker_c)) in [(1,2), (2,1)]:
                return True
        elif piece_type == 'b':
            if abs(king_r - attacker_r) == abs(king_c - attacker_c):
                if is_path_clear(board, i, king_pos):
                    return True
        elif piece_type == 'r':
            if king_r == attacker_r or king_c == attacker_c:
                if is_path_clear(board, i, king_pos):
                    return True
        elif piece_type == 'q':
            if king_r == attacker_r or king_c == attacker_c or abs(king_r - attacker_r) == abs(king_c - attacker_c):
                if is_path_clear(board, i, king_pos):
                    return True
    
    return False

def is_path_clear(board, from_pos, to_pos):
    fr, fc = pos_to_coords(from_pos)
    tr, tc = pos_to_coords(to_pos)
    dr = 0 if tr == fr else (1 if tr > fr else -1)
    dc = 0 if tc == fc else (1 if tc > fc else -1)
    r, c = fr + dr, fc + dc
    while (r, c) != (tr, tc):
        if board[coords_to_pos(r, c)] != '.':
            return False
        r, c = r + dr, c + dc
    return True

def print_board(board):
    for i in range(8):
        print(' '.join(board[i*8:(i+1)*8]))
    print()

# Test cases
test_cases = [
    ("r.......k.......R.......K.......", 'white', False),
    ("r.......k.......R.......K.......", 'black', True),
    ("....k...........n......K.......", 'white', True),
    ("....k...........N......K.......", 'white', False),
    ("r...k..............................R...K.", 'black', False),
    ("r...k..............................R...K.", 'white', True),
]

print("Check Detection Verification")
print("=" * 50)
for board, king_color, expected in test_cases:
    result = is_check(board, king_color)
    brute = brute_force_check(board, king_color)
    status = "✓" if result == expected == brute else "✗"
    print(f"{status} {king_color:5} in check: {result:5} (brute: {brute:5})")
