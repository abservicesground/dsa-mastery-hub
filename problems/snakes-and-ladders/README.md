# Snakes and Ladders (LeetCode #909)

## Problem Statement

Given an n×n board representing Snakes and Ladders, find minimum dice rolls to reach the last square. Board values of -1 mean no snake/ladder; otherwise teleport to that square.

## Solutions

### Approach 1 — BFS

**Code**
```python
def snakesAndLadders(self, board):
    from collections import deque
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
```

**Complexity**
- Time: O(n²). Space: O(n²).

## Related Problems
- [Word Ladder](../word-ladder/) — #127
