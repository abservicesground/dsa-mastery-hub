# Min Cost to Connect All Points (LeetCode #1584)

## Problem Statement

Given an array `points` where points[i] = [xᵢ, yᵢ], return the minimum cost to connect all points. The cost of connecting two points is the Manhattan distance |xᵢ - xⱼ| + |yᵢ - yⱼ|. All points must be connected with exactly one simple path between any two.

**Constraints:**
- 1 ≤ points.length ≤ 1000
- -10⁶ ≤ xᵢ, yᵢ ≤ 10⁶

## Examples

**Example 1:**
```
Input: points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
Output: 20
```

## Solutions

### Approach 1 — Prim's Algorithm (Min-Heap)

**Intuition**
Start from any point. Greedily add the cheapest edge connecting the MST to an unvisited point. Use a min-heap of (cost, point_index).

**Code**
```python
def minCostConnectPoints(self, points):
    import heapq
    n = len(points)
    visited = set()
    heap = [(0, 0)]  # (cost, point_index)
    total_cost = 0
    while len(visited) < n:
        cost, i = heapq.heappop(heap)
        if i in visited: continue
        visited.add(i)
        total_cost += cost
        for j in range(n):
            if j not in visited:
                dist = abs(points[i][0]-points[j][0]) + abs(points[i][1]-points[j][1])
                heapq.heappush(heap, (dist, j))
    return total_cost
```

**Complexity**
- Time: O(n² log n). Space: O(n²) for heap entries.

**When to use this approach**
- Best when: dense graph (all pairs connected). Prim's is natural for dense adjacency.

---

### Approach 2 — Kruskal's Algorithm

**Intuition**
Generate all edges, sort by weight, add edges that don't form a cycle (using Union-Find) until n-1 edges are added.

**Code**
```python
def minCostConnectPoints(self, points):
    n = len(points)
    edges = []
    for i in range(n):
        for j in range(i+1, n):
            dist = abs(points[i][0]-points[j][0]) + abs(points[i][1]-points[j][1])
            edges.append((dist, i, j))
    edges.sort()
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    total = 0
    count = 0
    for cost, u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total += cost
            count += 1
            if count == n - 1: break
    return total
```

**Complexity**
- Time: O(n² log n). Space: O(n²) for edges.

**When to use this approach**
- Best when: want to sort all edges; clear MST construction.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Prim's | O(n² log n) | O(n²) | Dense graphs |
| Kruskal's | O(n² log n) | O(n²) | Edge-sorted approach |

## Key Takeaway

MST (Minimum Spanning Tree) problems ask for the cheapest way to connect all nodes. Prim's (grow from one node) and Kruskal's (sort edges, union-find) are the two classic algorithms. For complete graphs (all pairs connected), both are O(n² log n). Manhattan distance is a common cost function in geometric MST problems.

## Related Problems

- [Network Delay Time](../network-delay-time/) — #743 — Shortest path (Dijkstra)
- [Course Schedule](../course-schedule/) — #207 — Graph traversal
- [Number of Islands](../number-of-islands/) — #200
- [Find if Path Exists in Graph](../find-if-path-exists-in-graph/) — #1971
