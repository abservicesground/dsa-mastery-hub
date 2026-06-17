"""
Pacific Atlantic Water Flow — LeetCode #417 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: DFS from borders and BFS from borders.
Both use the "reverse flow" technique — start from ocean edges and flow uphill.
"""

from typing import List
from collections import deque


# ==============================================================================
# Approach 1: DFS from Ocean Borders (Reverse Flow)
# ==============================================================================
# Time:  O(m * n) — each cell visited at most once per ocean
# Space: O(m * n) — visited sets + recursion stack

class DFSSolution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])
        pacific_reachable = set()   # cells that can send water to the Pacific
        atlantic_reachable = set()  # cells that can send water to the Atlantic

        def dfs(row: int, col: int, reachable: set) -> None:
            """Reverse-flow DFS: explore neighbors with height >= current."""
            reachable.add((row, col))
            for dr, dc in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                nr, nc = row + dr, col + dc
                # Move to neighbor if in bounds, unvisited, and height >= current
                # (reverse flow: water flows downhill, so reachability flows uphill)
                if (0 <= nr < m and 0 <= nc < n
                        and (nr, nc) not in reachable
                        and heights[nr][nc] >= heights[row][col]):
                    dfs(nr, nc, reachable)

        # Seed DFS from Pacific borders: top row and left column
        for j in range(n):
            dfs(0, j, pacific_reachable)
        for i in range(1, m):
            dfs(i, 0, pacific_reachable)

        # Seed DFS from Atlantic borders: bottom row and right column
        for j in range(n):
            dfs(m - 1, j, atlantic_reachable)
        for i in range(m - 1):
            dfs(i, n - 1, atlantic_reachable)

        # Answer is cells reachable from BOTH oceans
        return list(pacific_reachable & atlantic_reachable)


# ==============================================================================
# Approach 2: BFS from Ocean Borders (Reverse Flow)
# ==============================================================================
# Time:  O(m * n) — each cell visited at most once per ocean
# Space: O(m * n) — visited sets + queue (no recursion stack)

class BFSSolution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])

        def bfs(starts: list) -> set:
            """Multi-source BFS: expand uphill from all starting border cells."""
            queue = deque(starts)
            reachable = set(starts)
            while queue:
                row, col = queue.popleft()
                for dr, dc in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                    nr, nc = row + dr, col + dc
                    # Only move to unvisited neighbors with height >= current
                    if (0 <= nr < m and 0 <= nc < n
                            and (nr, nc) not in reachable
                            and heights[nr][nc] >= heights[row][col]):
                        reachable.add((nr, nc))  # mark visited before enqueueing
                        queue.append((nr, nc))
            return reachable

        # Pacific border: top row + left column (avoid double-counting (0,0))
        pacific_starts = [(0, j) for j in range(n)] + [(i, 0) for i in range(1, m)]
        # Atlantic border: bottom row + right column (avoid double-counting (m-1,n-1))
        atlantic_starts = [(m - 1, j) for j in range(n)] + [(i, n - 1) for i in range(m - 1)]

        pacific_reachable = bfs(pacific_starts)
        atlantic_reachable = bfs(atlantic_starts)

        # Intersection: cells that reach both oceans
        return list(pacific_reachable & atlantic_reachable)


# ==============================================================================
# LeetCode submission (uses the BFS approach — avoids recursion depth issues)
# ==============================================================================

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])

        # Build initial queues and visited sets for each ocean
        pacific_queue = deque()
        pacific_seen = set()
        atlantic_queue = deque()
        atlantic_seen = set()

        # Pacific borders: top row + left column
        for j in range(n):
            pacific_queue.append((0, j))
            pacific_seen.add((0, j))
        for i in range(1, m):
            pacific_queue.append((i, 0))
            pacific_seen.add((i, 0))

        # Atlantic borders: bottom row + right column
        for i in range(m):
            atlantic_queue.append((i, n - 1))
            atlantic_seen.add((i, n - 1))
        for j in range(n - 1):
            atlantic_queue.append((m - 1, j))
            atlantic_seen.add((m - 1, j))

        def expand(queue: deque, seen: set) -> None:
            """BFS expansion: flow uphill from border cells."""
            while queue:
                row, col = queue.popleft()
                for dr, dc in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                    nr, nc = row + dr, col + dc
                    if (0 <= nr < m and 0 <= nc < n
                            and (nr, nc) not in seen
                            and heights[nr][nc] >= heights[row][col]):
                        seen.add((nr, nc))
                        queue.append((nr, nc))

        expand(pacific_queue, pacific_seen)
        expand(atlantic_queue, atlantic_seen)

        # Return cells reachable from both oceans
        return list(pacific_seen & atlantic_seen)
