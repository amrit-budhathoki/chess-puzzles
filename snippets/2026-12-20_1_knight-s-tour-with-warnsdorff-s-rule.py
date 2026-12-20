# Title: Knight's Tour with Warnsdorff's Rule

# A knight's tour is a sequence of moves where a knight visits every square on a
# chessboard exactly once. Warnsdorff's rule is a heuristic: at each step, move the
# knight to the square from which it will have the fewest onward moves. This greedy
# strategy succeeds on most board sizes. We verify it works for an 8x8 board and
# visualize the tour order.

def knight_moves(r, c, n):
    """Return valid knight moves from (r,c) on an n×n board."""
    moves = []
    for dr, dc in [(2,1), (2,-1), (-2,1), (-2,-1), (1,2), (1,-2), (-1,2), (-1,-2)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n:
            moves.append((nr, nc))
    return moves

def count_onward_moves(r, c, board, n):
    """Count unvisited squares reachable from (r,c)."""
    count = 0
    for nr, nc in knight_moves(r, c, n):
        if board[nr][nc] == -1:
            count += 1
    return count

def warnsdorff_tour(n):
    """Find a knight's tour on an n×n board using Warnsdorff's rule."""
    board = [[-1] * n for _ in range(n)]
    r, c = 0, 0
    board[r][c] = 0
    move_count = 1
    
    while move_count < n * n:
        candidates = knight_moves(r, c, n)
        # Filter to unvisited squares only
        candidates = [(nr, nc) for nr, nc in candidates if board[nr][nc] == -1]
        
        if not candidates:
            return None  # Tour failed
        
        # Choose square with fewest onward moves (Warnsdorff's rule)
        candidates.sort(key=lambda pos: count_onward_moves(pos[0], pos[1], board, n))
        r, c = candidates[0]
        board[r][c] = move_count
        move_count += 1
    
    return board

def print_board(board):
    """Print the tour board with move numbers."""
    n = len(board)
    for row in board:
        print(" ".join(f"{val:3d}" for val in row))

def verify_tour(board):
    """Check that board contains a valid knight's tour."""
    n = len(board)
    vals = sorted([board[i][j] for i in range(n) for j in range(n)])
    if vals != list(range(n * n)):
        return False
    
    # Check consecutive moves are knight moves apart
    pos = {board[i][j]: (i, j) for i in range(n) for j in range(n)}
    for move in range(n * n - 1):
        r1, c1 = pos[move]
        r2, c2 = pos[move + 1]
        dr, dc = abs(r1 - r2), abs(c1 - c2)
        if not ((dr == 2 and dc == 1) or (dr == 1 and dc == 2)):
            return False
    return True

# Run the tour on 8×8 board
print("Knight's Tour on 8×8 board using Warnsdorff's Rule\n")
board = warnsdorff_tour(8)

if board:
    print_board(board)
    print(f"\nTour found: {verify_tour(board)}")
    print(f"Total squares visited: {sum(1 for i in range(8) for j in range(8) if board[i][j] >= 0)}")
else:
    print("Tour failed")

# Test on smaller board to verify algorithm
print("\n--- Verification on 5×5 board ---")
board_5 = warnsdorff_tour(5)
if board_5:
    print("5×5 tour found:", verify_tour(board_5))
else:
    print("5×5 tour failed")
