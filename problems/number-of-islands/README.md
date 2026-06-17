# Number of Islands

**LeetCode #200** | Medium | Array, Depth-First Search, Breadth-First Search, Union Find, Matrix

## Problem Statement

Given an `m x n` 2D binary grid where `'1'` represents land and `'0'` represents water, count the number of islands. An island is a group of adjacent land cells connected horizontally or vertically (not diagonally), surrounded by water. You may assume all four edges of the grid are surrounded by water.

**Constraints:**
- `1 <= m, n <= 300`
- `grid[i][j]` is `'0'` or `'1'`

---

## Examples

### Example 1

**Input:**
```
grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
```
**Output:** `1`

**Trace:**
- Start scanning from top-left. Cell `(0,0)` is `'1'` — increment island count to 1.
- Launch DFS/BFS from `(0,0)`. It visits and marks all connected `'1'` cells: `(0,0)`, `(0,1)`, `(0,2)`, `(0,3)`, `(1,0)`, `(1,1)`, `(1,3)`, `(2,0)`, `(2,1)` — turning each to `'0'`.
- Continue scanning. Every remaining cell is `'0'`, so no more islands are found.
- Return `1`.

### Example 2

**Input:**
```
grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
```
**Output:** `3`

**Trace:**
- Cell `(0,0)` is `'1'` — island count becomes 1. DFS marks `(0,0)`, `(0,1)`, `(1,0)`, `(1,1)` as visited.
- Continue scanning. Cells `(0,2)` through `(1,4)` are all `'0'` — skip.
- Cell `(2,2)` is `'1'` — island count becomes 2. DFS marks only `(2,2)` (no adjacent land).
- Cell `(3,3)` is `'1'` — island count becomes 3. DFS marks `(3,3)` and `(3,4)`.
- No more `'1'` cells remain. Return `3`.

### Example 3

**Input:**
```
grid = [
  ["1","0","1"],
  ["0","1","0"],
  ["1","0","1"]
]
```
**Output:** `5`

**Trace:**
- Each `'1'` is isolated — no two are horizontally or vertically adjacent.
- Every `'1'` cell starts a new island: `(0,0)`, `(0,2)`, `(1,1)`, `(2,0)`, `(2,2)`.
- Return `5`.

---

## Solutions

### Approach 1 — DFS (Recursive Flood Fill)

**Intuition**

When we find an unvisited land cell, it belongs to a new island. We launch a depth-first search from that cell, visiting every connected land cell and marking it as water (`'0'`) so it is never counted again. Each time we trigger a new DFS from the main loop, we have discovered a new island.

**Algorithm**

1. Iterate through every cell `(i, j)` in the grid.
2. When `grid[i][j] == '1'`, increment the island counter.
3. Call `dfs(i, j)`:
   - Base case: if `(i, j)` is out of bounds or `grid[i][j] != '1'`, return.
   - Mark `grid[i][j] = '0'` (sink the land to avoid revisiting).
   - Recurse on all four neighbors: up, down, left, right.
4. After the full scan, return the counter.

**Code**

```python
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        def dfs(i: int, j: int) -> None:
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != "1":
                return
            grid[i][j] = "0"              # sink this cell so we don't revisit
            dfs(i, j + 1)                  # right
            dfs(i + 1, j)                  # down
            dfs(i, j - 1)                  # left
            dfs(i - 1, j)                  # up

        num_islands = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    num_islands += 1       # found a new island
                    dfs(i, j)              # mark all its cells as visited
        return num_islands
```

**Complexity**

- **Time: O(m * n)** — Every cell is visited at most once during the scan and at most once during DFS, so total work is proportional to the grid size.
- **Space: O(m * n)** — In the worst case (grid entirely filled with `'1'`), the recursion stack reaches m * n frames deep.

**When to use this approach**

- **Best when:** You want the simplest, most readable solution. DFS flood fill is the default pattern for connected-component problems on grids.
- **Avoid when:** The grid is very large and entirely land — the recursion depth can cause a stack overflow (Python's default limit is ~1000 frames, and a 300x300 grid can require up to 90,000).

---

### Approach 2 — BFS (Iterative Flood Fill)

**Intuition**

Same idea as DFS — when we find a new land cell, explore all connected land and mark it visited. The difference is using a queue instead of recursion, which avoids stack overflow on large grids. BFS explores cells level by level outward from the starting cell.

**Algorithm**

1. Iterate through every cell `(i, j)` in the grid.
2. When `grid[i][j] == '1'`, increment the island counter and enqueue `(i, j)`.
3. Mark `grid[i][j] = '0'` immediately (before processing the queue).
4. While the queue is not empty:
   - Dequeue a cell `(x, y)`.
   - For each of its four neighbors `(nx, ny)`:
     - If in bounds and `grid[nx][ny] == '1'`, mark it `'0'` and enqueue it.
5. After the full scan, return the counter.

**Code**

```python
from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        num_islands = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    num_islands += 1
                    grid[i][j] = "0"          # mark before enqueueing
                    queue = deque([(i, j)])

                    while queue:
                        x, y = queue.popleft()
                        for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == "1":
                                grid[nx][ny] = "0"   # mark visited immediately
                                queue.append((nx, ny))

        return num_islands
```

**Complexity**

- **Time: O(m * n)** — Same as DFS; every cell is enqueued and processed at most once.
- **Space: O(min(m, n))** — The queue holds at most one "frontier layer." For a rectangular grid, the maximum frontier size is bounded by min(m, n). This is much better than DFS's O(m * n) stack in the worst case.

**When to use this approach**

- **Best when:** The grid is large and could be mostly land. BFS avoids recursion depth issues and has a tighter space bound in practice.
- **Avoid when:** The grid is small enough that DFS recursion depth is not a concern — DFS is simpler to write.

---

### Approach 3 — Union-Find (Disjoint Set Union)

**Intuition**

Model each land cell as a node in a disjoint set. For every pair of adjacent land cells, union their sets. After processing all adjacencies, the number of distinct sets (connected components) equals the number of islands. Union-Find is a general-purpose structure for connectivity queries and is especially useful when the problem involves dynamic merging of components.

**Algorithm**

1. Initialize a Union-Find structure with one element per cell. Set an island counter equal to the total number of `'1'` cells.
2. For each cell `(i, j)` where `grid[i][j] == '1'`:
   - Check its right neighbor `(i, j+1)` and its down neighbor `(i+1, j)` (checking only right and down avoids duplicate unions).
   - If the neighbor is also `'1'`, union the two cells. If they were in different sets, decrement the island counter.
3. Return the island counter.

**Code**

```python
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        parent = list(range(m * n))    # each cell is its own parent initially
        rank = [0] * (m * n)           # rank for union by rank optimization
        num_islands = 0

        # Count initial land cells
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    num_islands += 1

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path compression (halving)
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            nonlocal num_islands
            root_a, root_b = find(a), find(b)
            if root_a == root_b:
                return                         # already in the same component
            # Union by rank: attach the shorter tree under the taller one
            if rank[root_a] < rank[root_b]:
                root_a, root_b = root_b, root_a
            parent[root_b] = root_a
            if rank[root_a] == rank[root_b]:
                rank[root_a] += 1
            num_islands -= 1                   # two components merged into one

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    cell = i * n + j           # flatten 2D index to 1D
                    if j + 1 < n and grid[i][j + 1] == "1":
                        union(cell, cell + 1)  # merge with right neighbor
                    if i + 1 < m and grid[i + 1][j] == "1":
                        union(cell, cell + n)  # merge with below neighbor

        return num_islands
```

**Complexity**

- **Time: O(m * n * alpha(m * n))** — Each union/find operation is nearly O(1) thanks to path compression and union by rank. The inverse Ackermann function alpha grows so slowly it is effectively constant for all practical inputs.
- **Space: O(m * n)** — The `parent` and `rank` arrays each store one entry per cell.

**When to use this approach**

- **Best when:** The problem involves dynamic connectivity — cells being added or removed over time, or when you need to answer "are these two cells connected?" queries efficiently. Union-Find generalizes to problems like "Number of Islands II" (LeetCode #305).
- **Avoid when:** The problem is a simple static grid traversal. DFS/BFS are simpler and have the same time complexity without the overhead of maintaining the Union-Find structure.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| DFS (Recursive) | O(m * n) | O(m * n) | Simple grids, clean code, interviews |
| BFS (Iterative) | O(m * n) | O(min(m, n)) | Large grids, avoiding stack overflow |
| Union-Find | O(m * n * alpha(m * n)) | O(m * n) | Dynamic connectivity, "Islands II" follow-ups |

---

## Key Takeaway

Number of Islands is the canonical example of the **flood fill / connected components** pattern on a 2D grid. The core idea is universal: scan for an unvisited node, explore its entire connected component (marking cells as visited along the way), and count each exploration as one component. Whether you use DFS, BFS, or Union-Find, the underlying logic is the same — find and label connected regions. This pattern recurs in image processing (flood fill), graph theory (connected components), and many grid-based interview problems. Mastering it here means you can apply it immediately to any problem that asks "how many groups?" or "is cell A connected to cell B?"

---

## Related Problems

- **[130. Surrounded Regions](https://leetcode.com/problems/surrounded-regions/)** — Flood fill from borders to identify regions that are *not* surrounded, then flip the rest.
- **[695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/)** — Same flood fill traversal, but track the size of each component and return the largest.
- **[305. Number of Islands II](https://leetcode.com/problems/number-of-islands-ii/)** — Dynamic version where land cells are added one at a time; Union-Find is the natural fit.
- **[733. Flood Fill](https://leetcode.com/problems/flood-fill/)** — Direct application of DFS/BFS flood fill to recolor a connected region.
- **[547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/)** — Connected components on an adjacency matrix instead of a grid; same DFS/Union-Find ideas apply.
- **[994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)** — Multi-source BFS on a grid, a natural extension of the BFS approach here.
