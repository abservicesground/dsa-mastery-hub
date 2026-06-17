# Minimum Path Sum (LeetCode #64)

## Problem Statement

Given an m×n grid with non-negative numbers, find a path from top-left to bottom-right minimizing the sum. Move only right or down.

## Solutions

### Approach 1 — DP

**Code**
```python
def minPathSum(self, grid):
    m, n = len(grid), len(grid[0])
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0: continue
            elif i == 0: grid[i][j] += grid[i][j-1]
            elif j == 0: grid[i][j] += grid[i-1][j]
            else: grid[i][j] += min(grid[i-1][j], grid[i][j-1])
    return grid[m-1][n-1]
```

**Complexity:** Time O(m×n), Space O(1) in-place.

## Related Problems
- [Unique Paths](../unique-paths/) — #62
- [Climbing Stairs](../climbing-stairs/) — #70
