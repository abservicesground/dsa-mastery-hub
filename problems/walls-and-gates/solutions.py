# ============================================================
# Problem: Walls and Gates (LeetCode #286)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import deque

# --- Approach 1: Multi-Source BFS ---
# Time: O(m * n) | Space: O(m * n)
class MultiSourceBFSSolution:
    def wallsAndGates(self, rooms: list[list[int]]) -> None:
        if not rooms:
            return
        m, n = len(rooms), len(rooms[0])
        INF = 2147483647
        queue = deque()

        # Enqueue all gates as BFS sources
        for i in range(m):
            for j in range(n):
                if rooms[i][j] == 0:
                    queue.append((i, j))

        # BFS from all gates simultaneously
        while queue:
            r, c = queue.popleft()
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and rooms[nr][nc] == INF:
                    rooms[nr][nc] = rooms[r][c] + 1
                    queue.append((nr, nc))


# --- LeetCode Submission ---
class Solution:
    def wallsAndGates(self, rooms: list[list[int]]) -> None:
        if not rooms:
            return
        m, n = len(rooms), len(rooms[0])
        INF = 2147483647
        queue = deque()
        for i in range(m):
            for j in range(n):
                if rooms[i][j] == 0:
                    queue.append((i, j))
        while queue:
            r, c = queue.popleft()
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and rooms[nr][nc] == INF:
                    rooms[nr][nc] = rooms[r][c] + 1
                    queue.append((nr, nc))
