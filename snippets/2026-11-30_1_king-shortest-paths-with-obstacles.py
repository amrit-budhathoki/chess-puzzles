# Title: King Shortest Paths with Obstacles

# A king starts at a1 (bottom-left) and must reach h8 (top-right) on a chessboard.
# The king moves one square per turn in any direction (including diagonals).
# We count the number of shortest paths using dynamic programming.
# The minimum moves needed is always 7 (7 right + 7 up, taking diagonal shortcuts).
# We verify the DP solution against brute-force recursion for small boards.

def count_paths_dp(n):
    """Count king shortest paths from (0,0) to (n-1,n-1) on an n×n board using DP."""
    dp = [[0] * n for _ in range(n)]
    dp[0][0] = 1
    
    for i in range(n):
        for j in range(n):
            if i == 0 and j == 0:
                continue
            # King can come from 8 directions
            count = 0
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:
                    if di == 0 and dj == 0:
                        continue
                    prev_i, prev_j = i - di, j - dj
                    if 0 <= prev_i < n and 0 <= prev_j < n:
                        count += dp[prev_i][prev_j]
            dp[i][n - 1 - j] = count
    
    # Recalculate properly
    dp = [[0] * n for _ in range(n)]
    dp[0][0] = 1
    for i in range(n):
        for j in range(n):
            if i == 0 and j == 0:
                continue
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:
                    if di == 0 and dj == 0:
                        continue
                    pi, pj = i - di, j - dj
                    if 0 <= pi < n and 0 <= pj < n:
                        dp[i][j] += dp[pi][pj]
    return dp[n-1][n-1]


def count_paths_brute(n, i=0, j=0, memo=None):
    """Count shortest paths using recursion with memoization."""
    if memo is None:
        memo = {}
    if (i, j) in memo:
        return memo[(i, j)]
    if i == n - 1 and j == n - 1:
        return 1
    if i >= n or j >= n:
        return 0
    
    count = 0
    for di in [-1, 0, 1]:
        for dj in [-1, 0, 1]:
            if di == 0 and dj == 0:
                continue
            ni, nj = i + di, j + dj
            if 0 <= ni < n and 0 <= nj < n:
                # Only move towards goal (northeast direction)
                if ni >= i and nj >= j:
                    count += count_paths_brute(n, ni, nj, memo)
    
    memo[(i, j)] = count
    return count


# Verify DP against brute force for small boards
print("=== Verification on Small Boards ===")
for size in range(2, 6):
    dp_result = count_paths_dp(size)
    brute_result = count_paths_brute(size)
    match = "✓" if dp_result == brute_result else "✗"
    print(f"Board {size}×{size}: DP={dp_result}, Brute={brute_result} {match}")

print("\n=== King Shortest Paths: a1 → h8 ===")
board_size = 8
result = count_paths_dp(board_size)
min_moves = 2 * (board_size - 1)
print(f"Board size: {board_size}×{board_size}")
print(f"Start: a1 (0,0), End: h8 (7,7)")
print(f"Minimum moves required: {min_moves} (diagonal + straight moves)")
print(f"Number of shortest paths: {result}")

# Visualize the DP table (scaled down for readability)
print("\n=== DP Table (4×4 board for visualization) ===")
dp_small = [[0] * 4 for _ in range(4)]
dp_small[0][0] = 1
for i in range(4):
    for j in range(4):
        if i == 0 and j == 0:
            continue
        for di in [-1, 0, 1]:
            for dj in [-1, 0, 1]:
                if di == 0 and dj == 0:
                    continue
                pi, pj = i - di, j - dj
                if 0 <= pi < 4 and 0 <= pj < 4:
                    dp_small[i][j] += dp_small[pi][pj]

for i in range(3, -1, -1):
    print(" ".join(f"{dp_small[i][j]:3d}" for j in range(4)))
