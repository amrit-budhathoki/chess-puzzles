# Title: FEN Parser with Unicode Board Display and Piece Value Summary

# This program parses a FEN (Forsyth-Edwards Notation) string and displays the chess board
# using Unicode piece symbols. It also calculates and displays the material balance (sum of piece values).
# The idea demonstrates FEN parsing fundamentals: board position, active color, castling rights, and material counting.

def parse_fen(fen_string):
    """Parse FEN string and return board state."""
    parts = fen_string.split()
    board_fen = parts[0]
    active_color = parts[1] if len(parts) > 1 else 'w'
    castling = parts[2] if len(parts) > 2 else '-'
    en_passant = parts[3] if len(parts) > 3 else '-'
    halfmove = int(parts[4]) if len(parts) > 4 else 0
    fullmove = int(parts[5]) if len(parts) > 5 else 1
    
    return board_fen, active_color, castling, en_passant, halfmove, fullmove

def fen_to_board(board_fen):
    """Convert FEN board string to 8x8 board array."""
    board = []
    for rank in board_fen.split('/'):
        row = []
        for char in rank:
            if char.isdigit():
                row.extend(['.'] * int(char))
            else:
                row.append(char)
        board.append(row)
    return board

def board_to_unicode(board):
    """Convert board to Unicode piece representation."""
    piece_unicode = {
        'P': '♙', 'p': '♟', 'N': '♘', 'n': '♞',
        'B': '♗', 'b': '♝', 'R': '♖', 'r': '♜',
        'Q': '♕', 'q': '♛', 'K': '♔', 'k': '♚',
        '.': '·'
    }
    return piece_unicode

def display_board(board):
    """Display the board with ranks and files."""
    piece_unicode = board_to_unicode(board)
    print("\n  a b c d e f g h")
    for i, row in enumerate(board):
        rank = 8 - i
        print(f"{rank} ", end="")
        for piece in row:
            print(piece_unicode[piece] + " ", end="")
        print(f"{rank}")
    print("  a b c d e f g h\n")

def calculate_material(board):
    """Calculate material balance: white value - black value."""
    piece_values = {'P': 1, 'N': 3, 'B': 3, 'R': 5, 'Q': 9, 'K': 0}
    white_value = 0
    black_value = 0
    
    for row in board:
        for piece in row:
            if piece in piece_values:
                if piece.isupper():
                    white_value += piece_values[piece]
                else:
                    black_value += piece_values[piece]
    
    return white_value, black_value

# Test with classic positions
test_fens = [
    "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",  # Starting position
    "r1bqkb1r/pppp1ppp/2n2n2/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 4 4",  # Italian Game
    "8/8/8/4k3/8/8/8/4K3 w - - 0 1"  # King and pawn endgame
]

for fen in test_fens:
    board_fen, active_color, castling, en_passant, halfmove, fullmove = parse_fen(fen)
    board = fen_to_board(board_fen)
    
    print(f"FEN: {fen}")
    print(f"Active: {'White' if active_color == 'w' else 'Black'}, Castling: {castling}, En Passant: {en_passant}")
    
    display_board(board)
    
    white_val, black_val = calculate_material(board)
    balance = white_val - black_val
    print(f"Material: White={white_val}, Black={black_val}, Balance={balance:+d}\n")
