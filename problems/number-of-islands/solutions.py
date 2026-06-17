"""
Number of Islands — LeetCode #200 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches: DFS, BFS, and Union-Find.
"""

from typing import List
from collections import deque


# ==============================================================================
# Approach 1: DFS — Recursive Flood Fill
# ==============================================================================
# Time:  O(m * n) — each cell is visited at most once
# Space: O(m * n) — recursion stack in the worst case (grid entirely land)

class DFSSolution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        def dfs(i: int, j: int) -> None:
            # Out of bounds or already water — nothing to do
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != "1":
                return
            grid[i][j] = "0"  # sink this cell to mark it as visited
            dfs(i, j + 1)     # explore right
            dfs(i + 1, j)     # explore down
            dfs(i, j - 1)     # explore left
            dfs(i - 1, j)     # explore up

        num_islands = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    num_islands += 1  # found a new island
                    dfs(i, j)         # mark all connected land as visited
        return num_islands


# ==============================================================================
# Approach 2: BFS — Iterative Flood Fill
# ==============================================================================
# Time:  O(m * n) — each cell is enqueued and processed at most once
# Space: O(min(m, n)) — the queue holds at most one frontier layer

class BFSSolution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        num_islands = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    num_islands += 1
                    grid[i][j] = "0"              # mark before enqueueing
                    queue = deque([(i, j)])

                    while queue:
                        x, y = queue.popleft()
                        # Check all four cardinal neighbors
                        for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == "1":
                                grid[nx][ny] = "0"  # mark visited immediately to avoid duplicates
                                queue.append((nx, ny))

        return num_islands


# ==============================================================================
# Approach 3: Union-Find (Disjoint Set Union)
# ==============================================================================
# Time:  O(m * n * alpha(m * n)) — nearly O(m * n); alpha is inverse Ackermann
# Space: O(m * n) — parent and rank arrays

class UnionFindSolution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        parent = list(range(m * n))  # each cell starts as its own root
        rank = [0] * (m * n)         # rank for union-by-rank optimization
        num_islands = 0

        # Count initial land cells — each one is a separate component
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    num_islands += 1

        def find(x: int) -> int:
            """Find root with path compression (halving)."""
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path compression
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            """Merge two components; decrement island count if they differ."""
            nonlocal num_islands
            root_a, root_b = find(a), find(b)
            if root_a == root_b:
                return  # already in the same component
            # Union by rank: attach shorter tree under taller one
            if rank[root_a] < rank[root_b]:
                root_a, root_b = root_b, root_a
            parent[root_b] = root_a
            if rank[root_a] == rank[root_b]:
                rank[root_a] += 1
            num_islands -= 1  # two components merged into one

        # Only check right and down neighbors to avoid duplicate unions
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    cell = i * n + j  # flatten 2D coordinate to 1D index
                    if j + 1 < n and grid[i][j + 1] == "1":
                        union(cell, cell + 1)      # merge with right neighbor
                    if i + 1 < m and grid[i + 1][j] == "1":
                        union(cell, cell + n)      # merge with below neighbor

        return num_islands


# ==============================================================================
# LeetCode submission (uses the DFS approach — cleanest for the judge)
# ==============================================================================

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        def dfs(i, j):
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != "1":
                return
            grid[i][j] = "0"
            dfs(i, j + 1)
            dfs(i + 1, j)
            dfs(i, j - 1)
            dfs(i - 1, j)

        num_islands = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    num_islands += 1
                    dfs(i, j)
        return num_islands
