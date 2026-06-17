# ============================================================
# Problem: Max Area of Island (LeetCode #695)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import deque

# --- Approach 1: DFS ---
# Time: O(m * n) | Space: O(m * n) worst case recursion
class DFSSolution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        max_area = 0

        def dfs(row, col):
            if row < 0 or row >= rows or col < 0 or col >= cols or grid[row][col] == 0:
                return 0
            grid[row][col] = 0  # Mark visited
            area = 1
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                area += dfs(row + dr, col + dc)
            return area

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    max_area = max(max_area, dfs(r, c))
        return max_area


# --- Approach 2: BFS ---
# Time: O(m * n) | Space: O(min(m, n))
class BFSSolution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        max_area = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    area = 0
                    queue = deque([(r, c)])
                    grid[r][c] = 0
                    while queue:
                        row, col = queue.popleft()
                        area += 1
                        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                            nr, nc = row + dr, col + dc
                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                                grid[nr][nc] = 0
                                queue.append((nr, nc))
                    max_area = max(max_area, area)
        return max_area


# --- LeetCode Submission ---
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
                return 0
            grid[r][c] = 0
            return 1 + dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1)
        return max((dfs(r,c) for r in range(rows) for c in range(cols)), default=0)
