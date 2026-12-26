# Title: Pawn Structure Analysis from FEN

# This program parses a FEN string and analyzes pawn structure metrics:
# doubled pawns, isolated pawns, and passed pawns. It displays the board
# with Unicode pieces and highlights pawn structure weaknesses.

def parse_fen(fen):
    """Parse FEN string and return 8x8 board."""
    board_part = fen.split()[0]
    board = []
    for rank in board_part.split('/'):
        row = []
        for char in rank:
            if char.isdigit():
                row.extend(['.'] * int(char))
            else:
                row.append(char)
        board.append(row)
    return board

def display_board(board):
    """Display board with Unicode pieces."""
    piece_map = {
        'P': '♙', 'p': '♟', 'N': '♘', 'n': '♞',
        'B': '♗', 'b': '♝', 'R': '♖', 'r': '♜',
        'Q': '♕', 'q': '♛', 'K': '♔', 'k': '♚', '.': '·'
    }
    print("\n  a b c d e f g h")
    for i, rank in enumerate(board):
        print(f"{8-i} ", end="")
        for piece in rank:
            print(piece_map[piece] + " ", end="")
        print(f"{8-i}")
    print("  a b c d e f g h\n")

def analyze_pawns(board):
    """Analyze pawn structure."""
    white_pawns = {}  # col -> list of ranks
    black_pawns = {}
    
    for rank_idx, rank in enumerate(board):
        for col_idx, piece in enumerate(rank):
            if piece == 'P':
                if col_idx not in white_pawns:
                    white_pawns[col_idx] = []
                white_pawns[col_idx].append(rank_idx)
            elif piece == 'p':
                if col_idx not in black_pawns:
                    black_pawns[col_idx] = []
                black_pawns[col_idx].append(rank_idx)
    
    doubled_white = sum(1 for col in white_pawns if len(white_pawns[col]) > 1)
    doubled_black = sum(1 for col in black_pawns if len(black_pawns[col]) > 1)
    
    isolated_white = sum(1 for col in white_pawns 
                        if col-1 not in white_pawns and col+1 not in white_pawns)
    isolated_black = sum(1 for col in black_pawns 
                        if col-1 not in black_pawns and col+1 not in black_pawns)
    
    passed_white = 0
    for col in white_pawns:
        min_rank = min(white_pawns[col])
        blocked = False
        for adj_col in [col-1, col, col+1]:
            if adj_col in black_pawns:
                for black_rank in black_pawns[adj_col]:
                    if black_rank < min_rank:
                        blocked = True
        if not blocked:
            passed_white += 1
    
    passed_black = 0
    for col in black_pawns:
        max_rank = max(black_pawns[col])
        blocked = False
        for adj_col in [col-1, col, col+1]:
            if adj_col in white_pawns:
                for white_rank in white_pawns[adj_col]:
                    if white_rank > max_rank:
                        blocked = True
        if not blocked:
            passed_black += 1
    
    return {
        'doubled_white': doubled_white,
        'doubled_black': doubled_black,
        'isolated_white': isolated_white,
        'isolated_black': isolated_black,
        'passed_white': passed_white,
        'passed_black': passed_black
    }

fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
board = parse_fen(fen)
display_board(board)

stats = analyze_pawns(board)
print("Pawn Structure Analysis:")
print(f"White doubled pawns: {stats['doubled_white']}")
print(f"Black doubled pawns: {stats['doubled_black']}")
print(f"White isolated pawns: {stats['isolated_white']}")
print(f"Black isolated pawns: {stats['isolated_black']}")
print(f"White passed pawns: {stats['passed_white']}")
print(f"Black passed pawns: {stats['passed_black']}")

fen2 = "rnbqkbnr/pp1ppppp/8/2p5/4P3/8/PPPP1PPP/RNBQKBNR w KQkq c6 0 2"
print("\n--- Sicilian Defense Position ---")
board2 = parse_fen(fen2)
display_board(board2)
stats2 = analyze_pawns(board2)
print("Pawn Structure Analysis:")
print(f"White doubled pawns: {stats2['doubled_white']}")
print(f"Black doubled pawns: {stats2['doubled_black']}")
print(f"White isolated pawns: {stats2['isolated_white']}")
print(f"Black isolated pawns: {stats2['isolated_black']}")
print(f"White passed pawns: {stats2['passed_white']}")
print(f"Black passed pawns: {stats2['passed_black']}")
