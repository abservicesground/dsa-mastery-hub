# Network Delay Time (LeetCode #743)

## Problem Statement

You are given a network of n nodes labeled 1 to n, and a list of travel times as directed edges `times[i] = (u, v, w)` (source, target, weight). A signal is sent from node k. Return the minimum time for all nodes to receive the signal, or -1 if not all nodes are reachable.

**Constraints:**
- 1 ≤ k ≤ n ≤ 100
- 1 ≤ times.length ≤ 6000
- 0 ≤ w ≤ 100

## Examples

**Example 1:**
```
Input: times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2
Output: 2
From node 2: reach 1 and 3 in time 1, reach 4 via 3 in time 2.
```

**Example 2:**
```
Input: times = [[1,2,1]], n = 2, k = 2
Output: -1
Node 2 cannot reach node 1.
```

## Solutions

### Approach 1 — Dijkstra's Algorithm (Min-Heap)

**Intuition**
Classic shortest-path from a single source. Use a min-heap to always process the closest unvisited node first. The answer is the maximum shortest-path distance across all nodes.

**Algorithm**
1. Build adjacency list from edges.
2. Initialize min-heap with (0, k). Track visited set.
3. Pop minimum distance node. If visited, skip. Mark visited, record distance.
4. Push all unvisited neighbors with updated distances.
5. If all n nodes visited, return max distance. Else -1.

**Code**
```python
def networkDelayTime(self, times, n, k):
    import heapq
    from collections import defaultdict
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))
    dist = {}
    heap = [(0, k)]
    while heap:
        d, node = heapq.heappop(heap)
        if node in dist:
            continue
        dist[node] = d
        for neighbor, weight in graph[node]:
            if neighbor not in dist:
                heapq.heappush(heap, (d + weight, neighbor))
    return max(dist.values()) if len(dist) == n else -1
```

**Complexity**
- Time: O(E log V) — each edge processed once, heap operations are O(log V).
- Space: O(V + E).

**When to use this approach**
- Best when: non-negative weights (always the case here). Optimal for sparse graphs.
- Avoid when: negative weights exist (use Bellman-Ford).

---

### Approach 2 — Bellman-Ford

**Intuition**
Relax all edges n-1 times. After n-1 iterations, all shortest paths are found. Works with negative weights too (not needed here, but good to know).

**Code**
```python
def networkDelayTime(self, times, n, k):
    dist = [float('inf')] * (n + 1)
    dist[k] = 0
    for _ in range(n - 1):
        for u, v, w in times:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    max_dist = max(dist[1:])
    return max_dist if max_dist < float('inf') else -1
```

**Complexity**
- Time: O(V × E). Space: O(V).

**When to use this approach**
- Best when: negative weights, or simplicity. No priority queue needed.
- Avoid when: graph is large — Dijkstra is faster.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Dijkstra | O(E log V) | O(V + E) | Optimal for non-negative weights |
| Bellman-Ford | O(V × E) | O(V) | Handles negative weights, simpler code |

## Key Takeaway

Network Delay Time is a direct application of single-source shortest path. The answer is the max of all shortest distances (the last node to receive the signal determines the total delay). Dijkstra's with a min-heap is the standard for non-negative weighted graphs and is one of the most frequently tested graph algorithms.

## Related Problems

- [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) — #787 — Dijkstra with constraint
- [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) — #1584 — MST
- [Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/) — #1514
- [Course Schedule](../course-schedule/) — #207 — Topological sort
- [Clone Graph](../clone-graph/) — #133
