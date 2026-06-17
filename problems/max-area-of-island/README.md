# Max Area of Island (LeetCode #695)

## Problem Statement

You are given an m × n binary matrix `grid`. An island is a group of 1s connected 4-directionally. Return the maximum area of an island in the grid. If there is no island, return 0.

**Constraints:**
- m == grid.length, n == grid[i].length
- 1 ≤ m, n ≤ 50
- grid[i][j] is 0 or 1

## Examples

**Example 1:**
```
Input: grid = [[0,0,1,0,0,0,0,1,0,0,0,0,0],
               [0,0,0,0,0,0,0,1,1,1,0,0,0],
               [0,1,1,0,1,0,0,0,0,0,0,0,0],
               [0,1,0,0,1,1,0,0,1,0,1,0,0],
               [0,1,0,0,1,1,0,0,1,1,1,0,0],
               [0,0,0,0,0,0,0,0,0,0,1,0,0],
               [0,0,0,0,0,0,0,1,1,1,0,0,0],
               [0,0,0,0,0,0,0,1,1,0,0,0,0]]
Output: 6
```

## Solutions

### Approach 1 — DFS

**Intuition**
For each unvisited land cell, DFS to compute the island's area. Mark cells as visited by setting them to 0. Track the maximum area seen.

**Algorithm**
1. Iterate over all cells. For each land cell (1), run DFS.
2. DFS: mark cell as 0, recursively visit all 4 neighbors, return total area.
3. Track and return maximum area.

**Code**
```python
def maxAreaOfIsland(self, grid):
    rows, cols = len(grid), len(grid[0])
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
            return 0
        grid[r][c] = 0
        return 1 + dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1)
    return max((dfs(r,c) for r in range(rows) for c in range(cols)), default=0)
```

**Complexity**
- Time: O(m × n) — each cell visited once.
- Space: O(m × n) — recursion stack in worst case (all land).

**When to use this approach**
- Best when: concise recursive solution. Natural for "explore connected component" problems.
- Avoid when: grid is very large and recursion depth could cause stack overflow.

---

### Approach 2 — BFS

**Intuition**
Same idea but uses an explicit queue instead of recursion. Avoids stack overflow risk for very large grids.

**Algorithm**
1. For each land cell, BFS: enqueue it, mark visited, explore all connected land.
2. Count cells visited in each BFS. Track maximum.

**Code**
```python
def maxAreaOfIsland(self, grid):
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
                    for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                        nr, nc = row+dr, col+dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                            grid[nr][nc] = 0
                            queue.append((nr, nc))
                max_area = max(max_area, area)
    return max_area
```

**Complexity**
- Time: O(m × n).
- Space: O(min(m, n)) — queue size bounded by the smaller grid dimension.

**When to use this approach**
- Best when: grid is large and recursion depth is a concern.
- Avoid when: DFS is simpler and grid is small enough.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| DFS | O(m·n) | O(m·n) stack | Concise, small grids |
| BFS | O(m·n) | O(min(m,n)) | Large grids, no stack overflow |

## Key Takeaway

This is "Number of Islands" with area tracking — same DFS/BFS flood fill, but return the size of the largest component instead of the count. The pattern generalizes to any "find the largest connected component" problem on a grid or graph.

## Related Problems

- [Number of Islands](../number-of-islands/) — #200 — Count components instead of max area
- [Flood Fill](https://leetcode.com/problems/flood-fill/) — #733 — Simple flood fill
- [Island Perimeter](https://leetcode.com/problems/island-perimeter/) — #463
- [Rotting Oranges](../rotting-oranges/) — #994 — Multi-source BFS on grid
- [Number of Enclaves](https://leetcode.com/problems/number-of-enclaves/) — #1020
