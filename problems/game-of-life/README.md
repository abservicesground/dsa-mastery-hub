# Game of Life (LeetCode #289)

## Problem Statement

Given an m×n board, compute the next state of Conway's Game of Life in-place.

## Solutions

### Approach 1 — In-Place with State Encoding

**Intuition:** Encode transitions: 0→1 as 2, 1→0 as -1. After processing, map: 2→1, -1→0.

**Code**
```python
def gameOfLife(self, board):
    m, n = len(board), len(board[0])
    for i in range(m):
        for j in range(n):
            live = 0
            for di in [-1,0,1]:
                for dj in [-1,0,1]:
                    if di == 0 and dj == 0: continue
                    ni, nj = i+di, j+dj
                    if 0 <= ni < m and 0 <= nj < n and abs(board[ni][nj]) == 1:
                        live += 1
            if board[i][j] == 1 and (live < 2 or live > 3):
                board[i][j] = -1
            elif board[i][j] == 0 and live == 3:
                board[i][j] = 2
    for i in range(m):
        for j in range(n):
            if board[i][j] == 2: board[i][j] = 1
            elif board[i][j] == -1: board[i][j] = 0
```

**Complexity:** Time O(m×n), Space O(1).

## Related Problems
- [Set Matrix Zeroes](../set-matrix-zeroes/) — #73
