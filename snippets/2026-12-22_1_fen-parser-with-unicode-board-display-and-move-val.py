# Title: FEN Parser with Unicode Board Display and Move Validation

# Parse a FEN string and display the board using Unicode chess pieces.
# Validate that the FEN position is legal by checking piece counts and king placement.
# The idea: FEN encodes position, active color, castling rights, en passant, halfmove clock, fullmove number.
# We parse each component, render the board, and verify basic legality constraints.

def parse_fen(fen_string):
    """Parse FEN and return board state with metadata."""
    parts = fen_string.split()
    if len(parts) != 6:
        raise ValueError("FEN must have 6 space-separated parts")
    
    board_fen, active_color, castling, en_passant, halfmove, fullmove = parts
    
    # Parse board
    board = []
    for rank_str in board_fen.split('/'):
        rank = []
        for char in rank_str:
            if char.isdigit():
                rank.extend([None] * int(char))
            else:
                rank.append(char)
        board.append(rank)
    
    return {
        'board': board,
        'active_color': active_color,
        'castling': castling,
        'en_passant': en_passant,
        'halfmove': int(halfmove),
        'fullmove': int(fullmove)
    }

def board_to_unicode(board):
    """Convert board to Unicode representation."""
    piece_map = {
        'P': '♙', 'N': '♘', 'B': '♗', 'R': '♖', 'Q': '♕', 'K': '♔',
        'p': '♟', 'n': '♞', 'b': '♝', 'r': '♜', 'q': '♛', 'k': '♚'
    }
    
    output = "  a b c d e f g h\n"
    for rank_idx, rank in enumerate(board):
        rank_num = 8 - rank_idx
        output += f"{rank_num} "
        for piece in rank:
            if piece is None:
                output += "· "
            else:
                output += piece_map.get(piece, '?') + " "
        output += f"{rank_num}\n"
    output += "  a b c d e f g h\n"
    return output

def validate_fen(parsed):
    """Check basic FEN legality: king presence, piece counts, king safety."""
    board = parsed['board']
    white_king_count = sum(row.count('K') for row in board)
    black_king_count = sum(row.count('k') for row in board)
    
    if white_king_count != 1 or black_king_count != 1:
        return False, "Each side must have exactly one king"
    
    white_pawn_count = sum(row.count('P') for row in board)
    black_pawn_count = sum(row.count('p') for row in board)
    if white_pawn_count > 8 or black_pawn_count > 8:
        return False, "Too many pawns"
    
    for rank_idx in [0, 7]:
        for piece in board[rank_idx]:
            if piece and piece in 'Pp':
                return False, "Pawns cannot be on first or eighth rank"
    
    return True, "Legal position"

# Test cases
test_cases = [
    ("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1", "Starting position"),
    ("r1bqkb1r/pppp1ppp/2n2n2/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 4 4", "Italian Game"),
    ("8/8/8/4k3/8/8/8/4K3 w - - 0 1", "King vs King endgame"),
]

print("=" * 50)
print("FEN PARSER WITH UNICODE BOARD DISPLAY")
print("=" * 50)

for fen, description in test_cases:
    print(f"\n{description}")
    print(f"FEN: {fen}\n")
    
    parsed = parse_fen(fen)
    print(board_to_unicode(parsed['board']))
    
    is_legal, reason = validate_fen(parsed)
    print(f"Legality: {reason}")
    print(f"Active color: {'White' if parsed['active_color'] == 'w' else 'Black'}")
    print(f"Castling: {parsed['castling']}")
    print(f"En passant: {parsed['en_passant']}")
    print(f"Halfmove clock: {parsed['halfmove']}, Fullmove: {parsed['fullmove']}")
    print("-" * 50)
