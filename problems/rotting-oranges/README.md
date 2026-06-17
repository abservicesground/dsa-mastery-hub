# Rotting Oranges (LeetCode #994)

## Problem Statement

You are given an m × n grid where each cell can have one of three values: 0 (empty), 1 (fresh orange), 2 (rotten orange). Every minute, any fresh orange adjacent (4-directionally) to a rotten orange becomes rotten. Return the minimum number of minutes until no fresh orange remains. Return -1 if impossible.

**Constraints:**
- m == grid.length, n == grid[i].length
- 1 ≤ m, n ≤ 10
- grid[i][j] is 0, 1, or 2

## Examples

**Example 1:**
```
Input: grid = [[2,1,1],[1,1,0],[0,1,1]]
Output: 4

Minute 0: Rotten at (0,0)
Minute 1: (0,1), (1,0) rot
Minute 2: (0,2), (1,1) rot
Minute 3: (2,1) rots
Minute 4: (2,2) rots → all done
```

**Example 2:**
```
Input: grid = [[2,1,1],[0,1,1],[1,0,1]]
Output: -1

The orange at (2,0) is unreachable — blocked by empty cells.
```

## Solutions

### Approach 1 — Multi-Source BFS

**Intuition**
All rotten oranges spread simultaneously — this is multi-source BFS. Start by enqueuing all initially rotten oranges. Each BFS level represents one minute. When the queue empties, check if any fresh oranges remain.

**Algorithm**
1. Scan grid: enqueue all rotten oranges, count fresh ones.
2. If no fresh oranges, return 0.
3. BFS level by level: for each rotten orange, rot its fresh neighbors and enqueue them.
4. Each complete level = one minute.
5. After BFS: if fresh_count > 0, return -1; otherwise return minutes - 1.

**Code**
```python
def orangesRotting(self, grid):
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1
    if fresh == 0:
        return 0
    minutes = 0
    while queue:
        for _ in range(len(queue)):
            r, c = queue.popleft()
            for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))
        minutes += 1
    return minutes - 1 if fresh == 0 else -1
```

**Complexity**
- Time: O(m × n) — each cell visited at most once.
- Space: O(m × n) — queue can hold all cells.

**When to use this approach**
- Best when: this is the only approach needed. Multi-source BFS is the natural fit for "simultaneous spread" problems.
- Avoid when: N/A — this is the standard solution.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Multi-Source BFS | O(m·n) | O(m·n) | The only approach needed |

## Key Takeaway

Multi-source BFS — initializing the queue with all sources — is the canonical technique for "simultaneous spread from multiple origins." The BFS level corresponds to time steps. This pattern appears in shortest-path problems on unweighted grids, infection spread, and fire escape simulations.

## Related Problems

- [Number of Islands](../number-of-islands/) — #200 — Grid BFS/DFS
- [Walls and Gates](https://leetcode.com/problems/walls-and-gates/) — #286 — Multi-source BFS
- [Pacific Atlantic Water Flow](../pacific-atlantic-water-flow/) — #417 — Multi-source BFS from edges
- [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) — #1091
- [01 Matrix](https://leetcode.com/problems/01-matrix/) — #542 — Multi-source BFS
