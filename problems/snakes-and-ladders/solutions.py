# ============================================================
# Problem: Snakes and Ladders (LeetCode #909)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import deque

class BFSSolution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        def get_pos(s):
            r, c = divmod(s - 1, n)
            if r % 2 == 1: c = n - 1 - c
            return n - 1 - r, c

        visited = set()
        queue = deque([(1, 0)])
        visited.add(1)
        while queue:
            sq, moves = queue.popleft()
            for i in range(1, 7):
                next_sq = sq + i
                if next_sq > n * n: break
                r, c = get_pos(next_sq)
                if board[r][c] != -1:
                    next_sq = board[r][c]
                if next_sq == n * n: return moves + 1
                if next_sq not in visited:
                    visited.add(next_sq)
                    queue.append((next_sq, moves + 1))
        return -1

class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        def get_pos(s):
            r, c = divmod(s - 1, n)
            if r % 2 == 1: c = n - 1 - c
            return n - 1 - r, c
        visited = set()
        queue = deque([(1, 0)])
        visited.add(1)
        while queue:
            sq, moves = queue.popleft()
            for i in range(1, 7):
                next_sq = sq + i
                if next_sq > n * n: break
                r, c = get_pos(next_sq)
                if board[r][c] != -1:
                    next_sq = board[r][c]
                if next_sq == n * n: return moves + 1
                if next_sq not in visited:
                    visited.add(next_sq)
                    queue.append((next_sq, moves + 1))
        return -1
