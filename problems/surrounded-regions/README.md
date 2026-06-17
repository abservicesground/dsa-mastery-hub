# Surrounded Regions (LeetCode #130)

## Problem Statement

Given an m×n board containing 'X' and 'O', capture all regions that are surrounded by 'X'. A region is captured by flipping all 'O's to 'X's. An 'O' on the border (or connected to a border 'O') is NOT surrounded.

**Constraints:**
- m == board.length, n == board[i].length
- 1 ≤ m, n ≤ 200

## Examples

**Example 1:**
```
Input:                Output:
X X X X               X X X X
X O O X     →         X X X X
X X O X               X X X X
X O X X               X O X X
```

## Solutions

### Approach 1 — Border DFS

**Intuition**
Instead of finding surrounded regions, find UNsurrounded ones. Start DFS/BFS from every 'O' on the border, marking reachable 'O's as safe. Then flip all remaining 'O's to 'X'.

**Code**
```python
def solve(self, board):
    if not board: return
    m, n = len(board), len(board[0])
    def dfs(r, c):
        if r < 0 or r >= m or c < 0 or c >= n or board[r][c] != 'O':
            return
        board[r][c] = 'S'  # Mark as safe
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            dfs(r+dr, c+dc)
    # Mark border-connected O's
    for i in range(m):
        dfs(i, 0); dfs(i, n-1)
    for j in range(n):
        dfs(0, j); dfs(m-1, j)
    # Flip: S→O, O→X
    for i in range(m):
        for j in range(n):
            if board[i][j] == 'O': board[i][j] = 'X'
            elif board[i][j] == 'S': board[i][j] = 'O'
```

**Complexity**
- Time: O(m × n). Space: O(m × n) recursion.

**When to use this approach**
- Best when: always — "save the unsurrounded" is simpler than "find the surrounded."

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Border DFS | O(m·n) | O(m·n) | Only approach needed |

## Key Takeaway

When "surrounded" means "not connected to boundary," it's easier to start from the boundary and mark what's NOT surrounded. This inversion of the search direction is a powerful technique in grid problems.

## Related Problems

- [Number of Islands](../number-of-islands/) — #200
- [Pacific Atlantic Water Flow](../pacific-atlantic-water-flow/) — #417
- [Walls and Gates](../walls-and-gates/) — #286
