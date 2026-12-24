# Title: Minimum Knight Moves Between Two Squares

# A knight on a chessboard can move in an L-shape (2 squares in one direction,
# 1 square perpendicular). Given two squares, we find the minimum number of moves
# using BFS. BFS explores all reachable squares at distance d before distance d+1,
# guaranteeing the shortest path. We verify results against a brute-force search
# for small test cases.

from collections import deque

def knight_moves(start, end):
    """Return minimum moves for a knight from start to end using BFS."""
    if start == end:
        return 0
    
    # Knight move offsets: 2 in one direction, 1 perpendicular
    deltas = [(2,1), (2,-1), (-2,1), (-2,-1), (1,2), (1,-2), (-1,2), (-1,-2)]
    
    queue = deque([(start, 0)])
    visited = {start}
    
    while queue:
        (r, c), dist = queue.popleft()
        
        for dr, dc in deltas:
            nr, nc = r + dr, c + dc
            
            if (nr, nc) == end:
                return dist + 1
            
            if 0 <= nr < 8 and 0 <= nc < 8 and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(((nr, nc), dist + 1))
    
    return -1  # Unreachable (shouldn't happen on 8x8 board)

def brute_force_knight_moves(start, end, memo=None):
    """Verify BFS result with recursive brute force (memoized)."""
    if memo is None:
        memo = {}
    
    if start == end:
        return 0
    
    if start in memo:
        return memo[start]
    
    deltas = [(2,1), (2,-1), (-2,1), (-2,-1), (1,2), (1,-2), (-1,2), (-1,-2)]
    r, c = start
    
    min_moves = float('inf')
    for dr, dc in deltas:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 8 and 0 <= nc < 8:
            moves = 1 + brute_force_knight_moves((nr, nc), end, memo)
            min_moves = min(min_moves, moves)
    
    memo[start] = min_moves
    return min_moves

def coord_to_name(r, c):
    """Convert 0-indexed (row, col) to chess notation."""
    return chr(ord('a') + c) + str(8 - r)

def draw_board(start, end, path=None):
    """Draw an 8x8 board with start, end, and optional path marked."""
    board = [['.' for _ in range(8)] for _ in range(8)]
    
    if path:
        for r, c in path[1:-1]:
            if board[r][c] == '.':
                board[r][c] = '*'
    
    sr, sc = start
    er, ec = end
    board[sr][sc] = 'S'
    board[er][ec] = 'E'
    
    print("  a b c d e f g h")
    for i, row in enumerate(board):
        print(f"{8-i} {' '.join(row)}")

# Test cases
test_cases = [
    ((0, 0), (0, 1)),  # Adjacent squares: 3 moves
    ((0, 0), (1, 2)),  # One knight move: 1 move
    ((0, 0), (7, 7)),  # Opposite corner: 6 moves
    ((3, 3), (4, 5)),  # Middle positions
    ((0, 0), (0, 0)),  # Same square: 0 moves
]

print("Knight Minimum Move Puzzle\n")
print("=" * 50)

for start, end in test_cases:
    bfs_result = knight_moves(start, end)
    bf_result = brute_force_knight_moves(start, end)
    
    start_name = coord_to_name(*start)
    end_name = coord_to_name(*end)
    
    match = "✓" if bfs_result == bf_result else "✗ MISMATCH"
    print(f"\n{start_name} → {end_name}: {bfs_result} moves {match}")
    
    if bfs_result <= 3:
        draw_board(start, end)
