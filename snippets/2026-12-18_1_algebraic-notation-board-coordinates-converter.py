# Title: Algebraic Notation ↔ Board Coordinates Converter

# This program converts between algebraic notation (e.g., "e4") and board coordinates (row, col).
# It demonstrates the bijection between chess notation and 0-indexed array positions.
# The key insight: file (a-h) maps to column (0-7), rank (1-8) maps to row (7-0, inverted).
# We verify the formula against brute-force enumeration of all 64 squares.

def alg_to_coords(alg):
    """Convert algebraic notation (e.g., 'e4') to (row, col) coordinates."""
    file = ord(alg[0]) - ord('a')  # a-h -> 0-7
    rank = int(alg[1])              # 1-8
    row = 8 - rank                  # Invert: rank 8 -> row 0, rank 1 -> row 7
    col = file
    return (row, col)

def coords_to_alg(row, col):
    """Convert (row, col) coordinates to algebraic notation."""
    file = chr(col + ord('a'))
    rank = str(8 - row)
    return file + rank

def draw_board_with_square(row, col):
    """Draw a chessboard with a highlighted square."""
    for r in range(8):
        for c in range(8):
            if r == row and c == col:
                print("■", end=" ")
            else:
                print("·", end=" ")
        print(f"  rank {8 - r}")
    print("a b c d e f g h")

# Test the conversion formula against brute-force enumeration
print("=== Testing Conversion Formula ===\n")

all_squares = []
for rank in range(1, 9):
    for file in ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']:
        alg = file + str(rank)
        all_squares.append(alg)

print(f"Total squares: {len(all_squares)}")
print(f"Sample squares (brute-force enumeration):")
print(all_squares[::8])

# Verify formula: for each algebraic square, convert to coords then back
print("\n=== Verification (Alg → Coords → Alg) ===\n")
errors = 0
for alg in all_squares:
    row, col = alg_to_coords(alg)
    recovered_alg = coords_to_alg(row, col)
    if recovered_alg != alg:
        errors += 1
        print(f"ERROR: {alg} -> ({row}, {col}) -> {recovered_alg}")

print(f"Errors: {errors}/{len(all_squares)}")

# Demonstrate with specific squares
print("\n=== Specific Examples ===\n")
test_cases = ["a1", "h1", "a8", "h8", "e4", "d5"]
for alg in test_cases:
    row, col = alg_to_coords(alg)
    print(f"{alg:3s} → ({row}, {col})")
    draw_board_with_square(row, col)
    print()

# Verify coords_to_alg by checking all 64 squares
print("=== Inverse Verification (Coords → Alg → Coords) ===\n")
errors = 0
for row in range(8):
    for col in range(8):
        alg = coords_to_alg(row, col)
        recovered_row, recovered_col = alg_to_coords(alg)
        if (recovered_row, recovered_col) != (row, col):
            errors += 1
            print(f"ERROR: ({row}, {col}) -> {alg} -> ({recovered_row}, {recovered_col})")

print(f"Errors: {errors}/64")
print("\n✓ All conversions verified!")
