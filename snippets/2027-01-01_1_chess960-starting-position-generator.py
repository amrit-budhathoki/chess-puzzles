# Title: Chess960 Starting Position Generator

# Chess960 (Fischer Random Chess) requires placing pieces such that:
# - Rooks on different files, bishops on opposite colors, king between rooks.
# Generate a valid Chess960 starting position uniformly at random using the
# standard algorithm: place bishops on opposite colors, rooks with king between,
# then remaining pieces. Verify against brute-force enumeration (5040 valid positions).

import random

def generate_chess960():
    """Generate a valid Chess960 starting position."""
    # Place dark-squared bishop on one of 4 dark squares (1,3,5,7)
    dark_bishop = random.choice([1, 3, 5, 7])
    
    # Place light-squared bishop on one of 4 light squares (0,2,4,6)
    light_bishop = random.choice([0, 2, 4, 6])
    
    # Available squares after placing bishops
    occupied = {dark_bishop, light_bishop}
    available = [i for i in range(8) if i not in occupied]
    
    # Place queen on one of remaining 6 squares
    queen_idx = random.randint(0, 5)
    queen = available[queen_idx]
    available.pop(queen_idx)
    
    # Place knights on two of remaining 5 squares
    knight1_idx = random.randint(0, 4)
    knight1 = available[knight1_idx]
    available.pop(knight1_idx)
    
    knight2_idx = random.randint(0, 3)
    knight2 = available[knight2_idx]
    available.pop(knight2_idx)
    
    # Remaining 3 squares for king and rooks
    remaining = available
    
    # King must be between the two rooks
    rook1, king, rook2 = sorted(remaining)
    
    # Build position array: indices 0-7 represent files a-h
    position = [''] * 8
    position[dark_bishop] = 'B'
    position[light_bishop] = 'B'
    position[queen] = 'Q'
    position[knight1] = 'N'
    position[knight2] = 'N'
    position[rook1] = 'R'
    position[king] = 'K'
    position[rook2] = 'R'
    
    return position

def is_valid_chess960(pos):
    """Verify a position follows Chess960 rules."""
    # Two bishops on opposite colors
    dark_sq_bishops = sum(1 for i in pos if pos[i] == 'B' and i % 2 == 1)
    light_sq_bishops = sum(1 for i in pos if pos[i] == 'B' and i % 2 == 0)
    if dark_sq_bishops != 1 or light_sq_bishops != 1:
        return False
    
    # King between rooks
    rook_indices = [i for i in range(8) if pos[i] == 'R']
    king_idx = pos.index('K')
    if not (rook_indices[0] < king_idx < rook_indices[1]):
        return False
    
    # All pieces present
    if sorted(pos) != ['B', 'B', 'K', 'N', 'N', 'Q', 'R', 'R']:
        return False
    
    return True

def count_valid_positions_brute():
    """Brute-force count of all valid Chess960 positions."""
    count = 0
    pieces = ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']
    
    from itertools import permutations
    for perm in permutations(range(8)):
        pos = [''] * 8
        for i, piece_idx in enumerate(perm):
            pos[i] = pieces[piece_idx]
        if is_valid_chess960(pos):
            count += 1
    
    return count

def position_to_fen_rank(pos):
    """Convert position array to FEN rank string."""
    return '/'.join(pos)

def draw_board(pos):
    """Draw the Chess960 starting position."""
    files = 'abcdefgh'
    print("\nChess960 Position:")
    print("  " + ' '.join(files))
    print("8 " + ' '.join(pos))
    print()

random.seed(42)

# Generate and display a position
position = generate_chess960()
draw_board(position)

# Verify it's valid
valid = is_valid_chess960(position)
print(f"Valid Chess960 position: {valid}")
print(f"Position (files a-h): {position}")

# Verify total count against brute force (takes ~1 second)
print("\nVerifying total count...")
brute_force_count = count_valid_positions_brute()
print(f"Total valid Chess960 positions (brute force): {brute_force_count}")
print(f"Expected: 960")
print(f"Match: {brute_force_count == 960}")

# Generate a few more samples
print("\nFive random valid positions:")
for i in range(5):
    pos = generate_chess960()
    print(f"  {i+1}. {''.join(pos)}")
