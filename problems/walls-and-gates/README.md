# Walls and Gates (LeetCode #286)

## Problem Statement

Given a m×n grid initialized with: -1 (wall), 0 (gate), INF (empty room, = 2³¹-1). Fill each empty room with the distance to its nearest gate. If impossible, leave as INF.

**Constraints:**
- m == rooms.length, n == rooms[i].length
- 1 ≤ m, n ≤ 250
- rooms[i][j] is -1, 0, or 2³¹-1

## Examples

**Example 1:**
```
Input:
INF  -1   0  INF
INF INF INF  -1
INF  -1 INF  -1
  0  -1 INF INF

Output:
  3  -1   0   1
  2   2   1  -1
  1  -1   2  -1
  0  -1   3   4
```

## Solutions

### Approach 1 — Multi-Source BFS

**Intuition**
Start BFS simultaneously from all gates. Each gate is distance 0. BFS naturally finds the shortest distance to any gate for every room.

**Code**
```python
def wallsAndGates(self, rooms):
    from collections import deque
    if not rooms: return
    m, n = len(rooms), len(rooms[0])
    INF = 2147483647
    queue = deque()
    for i in range(m):
        for j in range(n):
            if rooms[i][j] == 0:
                queue.append((i, j))
    while queue:
        r, c = queue.popleft()
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and rooms[nr][nc] == INF:
                rooms[nr][nc] = rooms[r][c] + 1
                queue.append((nr, nc))
```

**Complexity**
- Time: O(m × n). Space: O(m × n).

**When to use this approach**
- Best when: always — multi-source BFS is optimal for nearest-source distance problems.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Multi-Source BFS | O(m·n) | O(m·n) | Only approach needed |

## Key Takeaway

Multi-source BFS is the key pattern when you need shortest distance to ANY of multiple sources. Instead of running BFS from each source separately (O(k·m·n)), start all sources in the queue at once (O(m·n)). This same technique applies to Rotting Oranges, 01 Matrix, and similar problems.

## Related Problems

- [Rotting Oranges](../rotting-oranges/) — #994 — Multi-source BFS
- [Number of Islands](../number-of-islands/) — #200
- [Pacific Atlantic Water Flow](../pacific-atlantic-water-flow/) — #417
