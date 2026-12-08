# Title: Minimum Knight Moves via BFS

# A knight on a chessboard can move in an L-shape (2 squares in one direction,
# 1 square perpendicular). This puzzle finds the minimum number of moves for a
# knight to go from one square to another using breadth-first search (BFS).
# BFS guarantees the shortest path in an unweighted graph.

from collections import deque

def knight_moves_bfs(start, end, board_size=8):
    """
    Returns minimum knight moves from start to end square using BFS.
    Squares are (row, col) tuples, 0-indexed.
    """
    if start == end:
        return 0
    
    # All 8 possible knight moves
    moves = [
        (2, 1), (2, -1), (-2, 1), (-2, -1),
        (1, 2), (1, -2), (-1, 2), (-1, -2)
    ]
    
    queue = deque([(start, 0)])  # (position, distance)
    visited = {start}
    
    while queue:
        (row, col), dist = queue.popleft()
        
        for dr, dc in moves:
            new_row, new_col = row + dr, col + dc
            new_pos = (new_row, new_col)
            
            if 0 <= new_row < board_size and 0 <= new_col < board_size:
                if new_pos == end:
                    return dist + 1
                
                if new_pos not in visited:
                    visited.add(new_pos)
                    queue.append((new_pos, dist + 1))
    
    return -1  # Unreachable (shouldn't happen on standard board)


def draw_board(start, end, path_squares, board_size=8):
    """Draw board with start (S), end (E), and path (.)"""
    board = [['·' for _ in range(board_size)] for _ in range(board_size)]
    
    for sq in path_squares:
        if sq != start and sq != end:
            board[sq[0]][sq[1]] = '.'
    
    board[start[0]][start[1]] = 'S'
    board[end[0]][end[1]] = 'E'
    
    for row in board:
        print(' '.join(row))
    print()


def reconstruct_path(start, end, board_size=8):
    """Reconstruct actual path taken by knight"""
    if start == end:
        return [start]
    
    moves = [
        (2, 1), (2, -1), (-2, 1), (-2, -1),
        (1, 2), (1, -2), (-1, 2), (-1, -2)
    ]
    
    queue = deque([(start, [start])])
    visited = {start}
    
    while queue:
        (row, col), path = queue.popleft()
        
        for dr, dc in moves:
            new_row, new_col = row + dr, col + dc
            new_pos = (new_row, new_col)
            
            if 0 <= new_row < board_size and 0 <= new_col < board_size:
                if new_pos == end:
                    return path + [new_pos]
                
                if new_pos not in visited:
                    visited.add(new_pos)
                    queue.append((new_pos, path + [new_pos]))
    
    return []


# Test cases
print("Knight Minimum Moves Puzzle\n")

test_cases = [
    ((0, 0), (7, 7), "Corner to opposite corner"),
    ((0, 0), (1, 2), "One knight move away"),
    ((3, 3), (4, 5), "Central board"),
    ((0, 0), (0, 0), "Same square"),
]

for start, end, description in test_cases:
    min_moves = knight_moves_bfs(start, end)
    path = reconstruct_path(start, end)
    print(f"{description}: {start} → {end}")
    print(f"Minimum moves: {min_moves}")
    print(f"Path: {' → '.join(str(sq) for sq in path)}")
    draw_board(start, end, path)
