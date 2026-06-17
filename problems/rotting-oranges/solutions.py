# ============================================================
# Problem: Rotting Oranges (LeetCode #994)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import deque

# --- Approach 1: Multi-Source BFS ---
# Time: O(m * n) | Space: O(m * n)
class BFSSolution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh_count = 0

        # Find all initially rotten oranges and count fresh ones
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh_count += 1

        if fresh_count == 0:
            return 0  # No fresh oranges to rot

        minutes = 0
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while queue:
            # Process all oranges that rot at the current minute
            for _ in range(len(queue)):
                row, col = queue.popleft()
                for dr, dc in directions:
                    new_row, new_col = row + dr, col + dc
                    if (0 <= new_row < rows and 0 <= new_col < cols
                            and grid[new_row][new_col] == 1):
                        grid[new_row][new_col] = 2  # Mark as rotten
                        fresh_count -= 1
                        queue.append((new_row, new_col))
            minutes += 1

        # Subtract 1 because the last level didn't rot anything new
        return minutes - 1 if fresh_count == 0 else -1


# --- LeetCode Submission ---
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        if fresh == 0:
            return 0
        minutes = 0
        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                    nr, nc = r+dr, c+dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))
            minutes += 1
        return minutes - 1 if fresh == 0 else -1
