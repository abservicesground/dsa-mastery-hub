# Pacific Atlantic Water Flow

**LeetCode #417** | Medium | Array, Depth-First Search, Breadth-First Search, Matrix

## Problem Statement

Given an `m x n` rectangular island grid where `heights[i][j]` represents the height above sea level at cell `(i, j)`, determine which cells can send water to **both** the Pacific and Atlantic oceans. Water flows from a cell to any adjacent cell (up, down, left, right) whose height is less than or equal to the current cell's height.

- The **Pacific Ocean** touches the island's top and left edges.
- The **Atlantic Ocean** touches the island's bottom and right edges.

Return a list of all grid coordinates `[r, c]` where water can reach both oceans.

**Constraints:**
- `1 <= m, n <= 200`
- `0 <= heights[i][j] <= 10^5`

---

## Examples

### Example 1

**Input:**
```
heights = [
  [1, 2, 2, 3, 5],
  [3, 2, 3, 4, 4],
  [2, 4, 5, 3, 1],
  [6, 7, 1, 4, 5],
  [5, 1, 1, 2, 4]
]
```
**Output:** `[[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]`

**Trace:**
- Cell `(0,4)` with height 5: water flows left along the top row to the Pacific, and flows down along the right column to the Atlantic.
- Cell `(2,2)` with height 5: this is a local peak. Water flows up-left toward the Pacific border and down-right toward the Atlantic border.
- Cell `(3,0)` with height 6: sits on the left edge (Pacific), and water flows down to `(4,0)` height 5, which is on both the left edge and bottom edge (Atlantic).

### Example 2

**Input:**
```
heights = [
  [1]
]
```
**Output:** `[[0,0]]`

**Trace:**
- The single cell touches both the top/left (Pacific) and bottom/right (Atlantic) edges simultaneously.

### Example 3

**Input:**
```
heights = [
  [1, 1],
  [1, 1]
]
```
**Output:** `[[0,0],[0,1],[1,0],[1,1]]`

**Trace:**
- All cells are equal height. Water can flow freely in any direction. Every cell reaches both borders.

---

## Solutions

### Approach 1 — DFS from Ocean Borders (Reverse Flow)

**Intuition**

Instead of checking from every cell whether water reaches both oceans (expensive), we reverse the problem: start from the ocean borders and flow *uphill*. A cell reachable by reverse-flow from the Pacific border can send water to the Pacific; likewise for the Atlantic. The answer is the intersection of the two reachable sets.

This "reverse thinking" avoids redundant work. A naive forward approach from each cell would repeat traversals that overlap heavily. By starting from the destination (ocean borders), each cell is visited at most twice total — once per ocean.

**Algorithm**

1. Initialize two visited sets: `pacific_reachable` and `atlantic_reachable`.
2. For the Pacific ocean, launch DFS from every cell on the top row and left column.
3. For the Atlantic ocean, launch DFS from every cell on the bottom row and right column.
4. In each DFS, move to a neighbor only if its height is **greater than or equal** to the current cell (reverse flow — water flows downhill, so reachability flows uphill).
5. Return the intersection of both sets.

**Code**

```python
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])
        pacific_reachable = set()
        atlantic_reachable = set()

        def dfs(row: int, col: int, reachable: set) -> None:
            reachable.add((row, col))
            for dr, dc in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                nr, nc = row + dr, col + dc
                if (0 <= nr < m and 0 <= nc < n
                        and (nr, nc) not in reachable
                        and heights[nr][nc] >= heights[row][col]):
                    dfs(nr, nc, reachable)

        # Start DFS from Pacific borders (top row + left column)
        for j in range(n):
            dfs(0, j, pacific_reachable)
        for i in range(1, m):
            dfs(i, 0, pacific_reachable)

        # Start DFS from Atlantic borders (bottom row + right column)
        for j in range(n):
            dfs(m - 1, j, atlantic_reachable)
        for i in range(m - 1):
            dfs(i, n - 1, atlantic_reachable)

        return list(pacific_reachable & atlantic_reachable)
```

**Complexity**

- **Time: O(m * n)** — Each cell is visited at most once per ocean traversal, so total work is 2 * m * n.
- **Space: O(m * n)** — The two reachable sets each store up to m * n cells, plus the recursion stack can reach O(m * n) in the worst case.

**When to use this approach**

- **Best when:** You want clean recursive code. DFS is natural for exploring connected regions and the recursion reads intuitively.
- **Avoid when:** The grid is very large (200x200 = 40,000 cells) and Python's recursion limit may be hit. Increase `sys.setrecursionlimit` or switch to BFS.

---

### Approach 2 — BFS from Ocean Borders (Reverse Flow)

**Intuition**

Same reverse-flow idea as DFS, but uses a queue for iterative traversal. This avoids recursion depth issues entirely and explores cells level by level outward from each ocean's border.

**Algorithm**

1. Seed two queues: one with all Pacific border cells, one with all Atlantic border cells. Add them to their respective visited sets.
2. For each queue, run BFS: dequeue a cell, check all four neighbors. If the neighbor has height >= current cell's height and has not been visited, add it to the visited set and enqueue it.
3. Return the intersection of the two visited sets.

**Code**

```python
from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])

        def bfs(starts: list) -> set:
            queue = deque(starts)
            reachable = set(starts)
            while queue:
                row, col = queue.popleft()
                for dr, dc in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                    nr, nc = row + dr, col + dc
                    if (0 <= nr < m and 0 <= nc < n
                            and (nr, nc) not in reachable
                            and heights[nr][nc] >= heights[row][col]):
                        reachable.add((nr, nc))
                        queue.append((nr, nc))
            return reachable

        # Pacific border: top row + left column
        pacific_starts = [(0, j) for j in range(n)] + [(i, 0) for i in range(1, m)]
        # Atlantic border: bottom row + right column
        atlantic_starts = [(m - 1, j) for j in range(n)] + [(i, n - 1) for i in range(m - 1)]

        pacific_reachable = bfs(pacific_starts)
        atlantic_reachable = bfs(atlantic_starts)

        return list(pacific_reachable & atlantic_reachable)
```

**Complexity**

- **Time: O(m * n)** — Each cell visited at most once per BFS traversal.
- **Space: O(m * n)** — The visited sets and queue can hold up to m * n entries. No recursion stack overhead.

**When to use this approach**

- **Best when:** The grid may be large. BFS is iterative and avoids recursion depth concerns. Also natural when you want level-order processing.
- **Avoid when:** The grid is small and you prefer the simpler recursive DFS code.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| DFS from Borders | O(m * n) | O(m * n) | Clean recursive code, smaller grids |
| BFS from Borders | O(m * n) | O(m * n) | Large grids, avoiding recursion limits |

---

## Key Takeaway

This problem teaches the **reverse thinking** pattern: instead of starting from every cell and checking if it reaches the destination, start from the destination and work backward. By flowing uphill from ocean borders, you reduce the problem from O(m * n) independent searches to just two traversals. This "start from the answer" technique appears frequently — in problems like Surrounded Regions (start from border `O`'s), Walls and Gates (multi-source BFS from gates), and any scenario where the destination set is known and small relative to the search space.

---

## Related Problems

- **[200. Number of Islands](https://leetcode.com/problems/number-of-islands/)** — Grid DFS/BFS for connected components; foundational for the traversal techniques used here.
- **[130. Surrounded Regions](https://leetcode.com/problems/surrounded-regions/)** — Another "start from borders" problem: DFS/BFS inward from edges to find safe regions.
- **[286. Walls and Gates](https://leetcode.com/problems/walls-and-gates/)** — Multi-source BFS from destination cells (gates), same reverse-flow pattern.
- **[1162. As Far from Land as Possible](https://leetcode.com/problems/as-far-from-land-as-possible/)** — Multi-source BFS from known cells outward into unknown territory.
- **[994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)** — Multi-source BFS spreading from initial rotten cells.
