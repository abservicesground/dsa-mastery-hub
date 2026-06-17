# ============================================================
# Problem: Swim in Rising Water (LeetCode #778)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

import heapq
from collections import deque

# --- Approach 1: Min-Heap (Modified Dijkstra) ---
# Time: O(n^2 * log n) | Space: O(n^2)
class MinHeapSolution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)
        visited = {(0, 0)}
        heap = [(grid[0][0], 0, 0)]  # (max_elevation, row, col)

        while heap:
            t, r, c = heapq.heappop(heap)
            if r == n - 1 and c == n - 1:
                return t
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    heapq.heappush(heap, (max(t, grid[nr][nc]), nr, nc))

        return -1


# --- Approach 2: Binary Search + BFS ---
# Time: O(n^2 * log(n^2)) | Space: O(n^2)
class BinarySearchSolution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)

        def can_swim(t):
            if grid[0][0] > t:
                return False
            visited = {(0, 0)}
            queue = deque([(0, 0)])
            while queue:
                r, c = queue.popleft()
                if r == n - 1 and c == n - 1:
                    return True
                for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < n and 0 <= nc < n and
                            (nr, nc) not in visited and grid[nr][nc] <= t):
                        visited.add((nr, nc))
                        queue.append((nr, nc))
            return False

        lo, hi = grid[0][0], n * n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if can_swim(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo


# --- LeetCode Submission ---
class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)
        visited = {(0, 0)}
        heap = [(grid[0][0], 0, 0)]
        while heap:
            t, r, c = heapq.heappop(heap)
            if r == n - 1 and c == n - 1:
                return t
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    heapq.heappush(heap, (max(t, grid[nr][nc]), nr, nc))
        return -1
