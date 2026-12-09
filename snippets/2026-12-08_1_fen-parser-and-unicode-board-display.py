# Title: FEN Parser and Unicode Board Display

# This program parses a FEN (Forsyth-Edwards Notation) string and displays
# the chess board using Unicode piece symbols. FEN is the standard notation
# for describing a particular board position. We parse the board portion
# (first component) and render it with proper Unicode chess symbols.

def fen_to_board(fen_board_part):
    """Parse FEN board notation and return 8x8 board as list of lists."""
    board = []
    for rank in fen_board_part.split('/'):
        row = []
        for char in rank:
            if char.isdigit():
                row.extend([None] * int(char))
            else:
                row.append(char)
        board.append(row)
    return board

def piece_to_unicode(piece):
    """Convert piece character to Unicode symbol."""
    if piece is None:
        return '·'
    piece_map = {
        'K': '♔', 'Q': '♕', 'R': '♖', 'B': '♗', 'N': '♘', 'P': '♙',
        'k': '♚', 'q': '♛', 'r': '♜', 'b': '♝', 'n': '♞', 'p': '♟'
    }
    return piece_map.get(piece, '?')

def print_board(board):
    """Print the board with ranks and files labeled."""
    print("\n  a b c d e f g h")
    for rank_idx, row in enumerate(board):
        rank_num = 8 - rank_idx
        print(f"{rank_num} ", end="")
        for piece in row:
            print(piece_to_unicode(piece) + " ", end="")
        print(f"{rank_num}")
    print("  a b c d e f g h\n")

def count_pieces(board):
    """Count all pieces on the board."""
    counts = {}
    for row in board:
        for piece in row:
            if piece:
                counts[piece] = counts.get(piece, 0) + 1
    return counts

# Test with classic starting position
start_fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"
print("Starting Position (FEN):")
print(start_fen)
board = fen_to_board(start_fen)
print_board(board)
pieces = count_pieces(board)
print("Piece count:", pieces)

# Test with Scholar's Mate position (after 1.e4 e5 2.Bc4 Nc6 3.Qh5 Nf6? 4.Qxf7#)
scholars_fen = "rnbqkb1r/pppp1ppp/5n2/4p3/2B1P3/8/PPPP1PPP/RNBQK1NR"
print("\nScholar's Mate Position (after Qxf7#):")
print(scholars_fen)
board = fen_to_board(scholars_fen)
print_board(board)
pieces = count_pieces(board)
print("Piece count:", pieces)

# Test with endgame position (K+Q vs K)
endgame_fen = "8/8/8/4k3/8/8/4KQ2/8"
print("\nEndgame Position (K+Q vs K):")
print(endgame_fen)
board = fen_to_board(endgame_fen)
print_board(board)
pieces = count_pieces(board)
print("Piece count:", pieces)

# Verify piece count matches manual count for starting position
expected_counts = {
    'P': 8, 'N': 2, 'B': 2, 'R': 2, 'Q': 1, 'K': 1,
    'p': 8, 'n': 2, 'b': 2, 'r': 2, 'q': 1, 'k': 1
}
start_board = fen_to_board(start_fen)
start_counts = count_pieces(start_board)
assert start_counts == expected_counts, "Starting position piece count mismatch"
print("✓ Piece count verification passed for starting position")
