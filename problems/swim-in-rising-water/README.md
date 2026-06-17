# Swim in Rising Water (LeetCode #778)

## Problem Statement

Given an n×n grid where grid[i][j] represents elevation, find the minimum time t such that you can swim from (0,0) to (n-1,n-1). At time t, the water level is t, and you can swim through any cell with elevation ≤ t.

**Constraints:**
- n == grid.length == grid[i].length
- 1 ≤ n ≤ 50
- 0 ≤ grid[i][j] < n²
- All values are unique

## Examples

**Example 1:**
```
Input: grid = [[0,2],[1,3]]
Output: 3
At t=3 all cells are swimmable.
```

## Solutions

### Approach 1 — Min-Heap (Modified Dijkstra)

**Intuition**
Use a min-heap to always expand the cell with the lowest elevation. The answer is the maximum elevation encountered on the path from (0,0) to (n-1,n-1), minimized across all paths. This is essentially Dijkstra where the "distance" is the max elevation along the path.

**Code**
```python
def swimInWater(self, grid):
    import heapq
    n = len(grid)
    visited = set()
    heap = [(grid[0][0], 0, 0)]
    visited.add((0, 0))
    while heap:
        t, r, c = heapq.heappop(heap)
        if r == n - 1 and c == n - 1:
            return t
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:
                visited.add((nr, nc))
                heapq.heappush(heap, (max(t, grid[nr][nc]), nr, nc))
    return -1
```

**Complexity**
- Time: O(n² log n). Space: O(n²).

**When to use this approach**
- Best when: always — modified Dijkstra for minimax path.

---

### Approach 2 — Binary Search + BFS

**Intuition**
Binary search on the answer t. For each t, check via BFS whether a path exists from (0,0) to (n-1,n-1) using only cells with elevation ≤ t.

**Code**
```python
def swimInWater(self, grid):
    from collections import deque
    n = len(grid)
    def can_swim(t):
        if grid[0][0] > t: return False
        visited = {(0, 0)}
        queue = deque([(0, 0)])
        while queue:
            r, c = queue.popleft()
            if r == n-1 and c == n-1: return True
            for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                nr, nc = r+dr, c+dc
                if 0<=nr<n and 0<=nc<n and (nr,nc) not in visited and grid[nr][nc] <= t:
                    visited.add((nr,nc))
                    queue.append((nr,nc))
        return False
    lo, hi = grid[0][0], n*n - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if can_swim(mid): hi = mid
        else: lo = mid + 1
    return lo
```

**Complexity**
- Time: O(n² log(n²)). Space: O(n²).

**When to use this approach**
- Best when: learning binary search on answer.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Min-Heap | O(n² log n) | O(n²) | Optimal |
| Binary Search + BFS | O(n² log n²) | O(n²) | Conceptual |

## Key Takeaway

This is a "minimax path" problem: minimize the maximum edge weight on any path. Modified Dijkstra (using max instead of sum for path cost) solves it directly. This pattern appears in network reliability and bottleneck shortest path problems.

## Related Problems

- [Network Delay Time](../network-delay-time/) — #743 — Standard Dijkstra
- [Min Cost to Connect All Points](../min-cost-to-connect-all-points/) — #1584
- [Koko Eating Bananas](../koko-eating-bananas/) — #875 — Binary search on answer
