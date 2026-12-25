# Title: Algebraic Notation to Board Coordinates Bidirectional Converter

# This program converts between algebraic chess notation (e.g., "e4") and 0-indexed
# board coordinates (row, col). It demonstrates the mathematical relationship:
# file (a-h) maps to columns (0-7), rank (1-8) maps to rows (7-0, inverted).
# We verify formulas against brute force enumeration of all 64 squares.

def alg_to_coords(alg: str) -> tuple:
    """Convert algebraic notation like 'e4' to (row, col) coordinates."""
    file_char = alg[0]
    rank_char = alg[1]
    col = ord(file_char) - ord('a')
    row = 8 - int(rank_char)
    return (row, col)

def coords_to_alg(row: int, col: int) -> str:
    """Convert (row, col) coordinates to algebraic notation."""
    file_char = chr(ord('a') + col)
    rank_char = str(8 - row)
    return file_char + rank_char

def verify_bidirectional():
    """Verify formulas work bidirectionally for all 64 squares."""
    all_squares = []
    for rank in range(1, 9):
        for file in 'abcdefgh':
            alg = file + str(rank)
            all_squares.append(alg)
    
    print("Verifying bidirectional conversion for all 64 squares:")
    errors = 0
    for alg in all_squares:
        row, col = alg_to_coords(alg)
        alg_back = coords_to_alg(row, col)
        if alg != alg_back:
            print(f"ERROR: {alg} -> ({row}, {col}) -> {alg_back}")
            errors += 1
    
    if errors == 0:
        print(f"✓ All {len(all_squares)} squares verified correctly!\n")
    return errors == 0

def demo_examples():
    """Show some example conversions."""
    test_cases = [
        ("a1", (7, 0)),
        ("h1", (7, 7)),
        ("a8", (0, 0)),
        ("h8", (0, 7)),
        ("e4", (4, 4)),
        ("d5", (3, 3)),
    ]
    
    print("Example conversions:")
    for alg, expected_coords in test_cases:
        coords = alg_to_coords(alg)
        status = "✓" if coords == expected_coords else "✗"
        print(f"{status} {alg:3s} ↔ {coords}")
    print()

def visualize_board():
    """Draw a chessboard with coordinates labeled."""
    print("Chessboard with algebraic labels (top) and (row, col) coordinates (bottom):")
    print("    ", "  ".join('abcdefgh'))
    print("   " + "+" + "+".join(["---"] * 8) + "+")
    for row in range(8):
        rank = 8 - row
        print(f" {rank} |", end="")
        for col in range(8):
            alg = coords_to_alg(row, col)
            print(f" {alg} |", end="")
        print()
        print("   " + "+" + "+".join(["---"] * 8) + "+")
    print()

def demo_distance():
    """Show coordinate differences useful for move validation."""
    print("Example: Knight move from e4 to f6")
    r1, c1 = alg_to_coords("e4")
    r2, c2 = alg_to_coords("f6")
    dr, dc = abs(r2 - r1), abs(c2 - c1)
    print(f"e4 = ({r1}, {c1}), f6 = ({r2}, {c2})")
    print(f"Distance: Δrow={dr}, Δcol={dc}")
    is_knight_move = (dr == 2 and dc == 1) or (dr == 1 and dc == 2)
    print(f"Valid knight move: {is_knight_move}\n")

if __name__ == "__main__":
    verify_bidirectional()
    demo_examples()
    visualize_board()
    demo_distance()
