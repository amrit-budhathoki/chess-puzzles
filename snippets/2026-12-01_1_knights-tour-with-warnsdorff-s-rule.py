# Title: Knights Tour with Warnsdorff's Rule

# Warnsdorff's rule: always move the knight to the square from which
# it will have the fewest onward moves. This greedy heuristic solves
# the knight's tour problem efficiently on standard 8x8 boards.
# We verify correctness by checking the tour is complete and valid.

def get_knight_moves(r, c, n):
    """Return valid knight moves from (r, c) on an nxn board."""
    moves = []
    for dr, dc in [(2,1), (2,-1), (-2,1), (-2,-1), (1,2), (1,-2), (-1,2), (-1,-2)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n:
            moves.append((nr, nc))
    return moves

def count_onward_moves(r, c, board, n):
    """Count unvisited squares reachable from (r, c)."""
    count = 0
    for nr, nc in get_knight_moves(r, c, n):
        if board[nr][nc] == -1:
            count += 1
    return count

def knights_tour_warnsdorff(n, start_r=0, start_c=0):
    """Find a knight's tour using Warnsdorff's rule."""
    board = [[-1] * n for _ in range(n)]
    board[start_r][start_c] = 0
    r, c = start_r, start_c
    
    for move_num in range(1, n * n):
        # Get all valid next moves
        next_moves = get_knight_moves(r, c, n)
        next_moves = [(nr, nc) for nr, nc in next_moves if board[nr][nc] == -1]
        
        if not next_moves:
            return None  # Dead end
        
        # Sort by Warnsdorff's rule: fewest onward moves first
        next_moves.sort(key=lambda pos: count_onward_moves(pos[0], pos[1], board, n))
        
        r, c = next_moves[0]
        board[r][c] = move_num
    
    return board

def print_board(board):
    """Print the tour board nicely."""
    n = len(board)
    max_num = n * n - 1
    width = len(str(max_num))
    for row in board:
        print("  ".join(f"{num:>{width}}" for num in row))

def verify_tour(board):
    """Verify the tour visits all squares exactly once and is valid."""
    n = len(board)
    if set(val for row in board for val in row) != set(range(n * n)):
        return False
    
    # Check each consecutive pair of moves
    for move_num in range(n * n - 1):
        r1, c1 = None, None
        r2, c2 = None, None
        for i in range(n):
            for j in range(n):
                if board[i][j] == move_num:
                    r1, c1 = i, j
                if board[i][j] == move_num + 1:
                    r2, c2 = i, j
        
        # Check if move is a valid knight move
        if abs(r1 - r2) + abs(c1 - c2) != 3 or abs(r1 - r2) * abs(c1 - c2) != 2:
            return False
    
    return True

# Test on 8x8 board
print("Knight's Tour using Warnsdorff's Rule (8x8 board)")
print("=" * 50)
board = knights_tour_warnsdorff(8)
if board and verify_tour(board):
    print("\n✓ Tour found and verified!")
    print("\nMove sequence (sample first 16 moves):")
    n = len(board)
    moves = [(0, 0)] * (n * n)
    for i in range(n):
        for j in range(n):
            moves[board[i][j]] = (i, j)
    for i in range(min(16, len(moves))):
        print(f"  Move {i:2d}: {moves[i]}")
    print(f"  ... (total {n*n} moves)")
    print("\nBoard (move numbers):")
    print_board(board)
else:
    print("✗ Tour not found or invalid")
