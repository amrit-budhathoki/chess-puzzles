# Title: Knight Move Graph Degree Heatmap

# A knight can move to at most 8 squares from any position on a chessboard.
# This program calculates the degree (number of valid knight moves) from each square
# and visualizes it as a heatmap. Corner squares have degree 2, edge squares have degree 3-4,
# and central squares have degree 8. We verify the formula against brute force.

def knight_degree(row, col, board_size=8):
    """Calculate the degree (number of valid knight moves) from a given square."""
    moves = [
        (-2, -1), (-2, 1), (-1, -2), (-1, 2),
        (1, -2), (1, 2), (2, -1), (2, 1)
    ]
    count = 0
    for dr, dc in moves:
        nr, nc = row + dr, col + dc
        if 0 <= nr < board_size and 0 <= nc < board_size:
            count += 1
    return count

def brute_force_degree(row, col, board_size=8):
    """Brute force verification of knight degree."""
    degree = 0
    for target_row in range(board_size):
        for target_col in range(board_size):
            dr = abs(target_row - row)
            dc = abs(target_col - col)
            if (dr == 2 and dc == 1) or (dr == 1 and dc == 2):
                degree += 1
    return degree

def verify_small_cases():
    """Verify formula against brute force for all squares on 8x8 board."""
    for row in range(8):
        for col in range(8):
            formula = knight_degree(row, col)
            brute = brute_force_degree(row, col)
            assert formula == brute, f"Mismatch at ({row}, {col}): {formula} vs {brute}"
    print("✓ All 64 squares verified: formula matches brute force\n")

def print_heatmap():
    """Print knight degree heatmap for 8x8 chessboard."""
    print("Knight Move Degree Heatmap (8x8 board):")
    print("=" * 40)
    
    # Build degree grid
    degrees = [[knight_degree(r, c) for c in range(8)] for r in range(8)]
    
    # Print with ASCII visualization
    print("    a b c d e f g h")
    print("   ┌─────────────────┐")
    for row in range(8):
        print(f" {8-row} │", end="")
        for col in range(8):
            degree = degrees[row][col]
            # Use block characters for heatmap intensity
            if degree <= 2:
                char = "░"  # Light (corners)
            elif degree <= 4:
                char = "▒"  # Medium (edges)
            elif degree <= 6:
                char = "▓"  # Dark (near-center)
            else:
                char = "█"  # Very dark (center)
            print(f"{char} ", end="")
        print(f"│ {8-row}")
    print("   └─────────────────┘")
    print("    a b c d e f g h\n")
    
    # Print numeric grid
    print("Numeric Degree Values:")
    print("    a b c d e f g h")
    for row in range(8):
        print(f" {8-row} ", end="")
        for col in range(8):
            print(f"{degrees[row][col]} ", end="")
        print(f" {8-row}")
    print("    a b c d e f g h\n")
    
    return degrees

def analyze_degree_distribution(degrees):
    """Analyze and report degree distribution statistics."""
    flat = [d for row in degrees for d in row]
    degree_counts = {}
    for d in flat:
        degree_counts[d] = degree_counts.get(d, 0) + 1
    
    print("Degree Distribution:")
    for degree in sorted(degree_counts.keys()):
        count = degree_counts[degree]
        percentage = 100 * count / 64
        bar = "█" * count
        print(f"  Degree {degree}: {count:2d} squares ({percentage:5.1f}%) {bar}")
    
    print(f"\nStatistics:")
    print(f"  Min degree: {min(flat)} (corners)")
    print(f"  Max degree: {max(flat)} (center)")
    print(f"  Mean degree: {sum(flat)/len(flat):.2f}")

# Main execution
verify_small_cases()
degrees = print_heatmap()
analyze_degree_distribution(degrees)
