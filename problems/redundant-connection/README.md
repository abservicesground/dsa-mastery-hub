# Redundant Connection (LeetCode #684)

## Problem Statement

Given a graph that was originally a tree with n nodes (1 to n) plus one additional edge, find the edge that can be removed to restore the tree. If there are multiple answers, return the one that occurs last in the input.

**Constraints:**
- n == edges.length
- 3 ≤ n ≤ 1000
- edges[i].length == 2, 1 ≤ aᵢ < bᵢ ≤ n
- No repeated edges

## Examples

**Example 1:**
```
Input: edges = [[1,2],[1,3],[2,3]]
Output: [2,3]
Removing [2,3] leaves a valid tree: 1-2, 1-3.
```

## Solutions

### Approach 1 — Union-Find

**Intuition**
Process edges one by one. If both endpoints are already in the same component (same root in Union-Find), this edge creates the cycle — it's the redundant one.

**Code**
```python
def findRedundantConnection(self, edges):
    parent = list(range(len(edges) + 1))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return [u, v]
        parent[ru] = rv
    return []
```

**Complexity**
- Time: O(n × α(n)) ≈ O(n). Space: O(n).

**When to use this approach**
- Best when: always — Union-Find naturally detects cycles during edge insertion.

---

### Approach 2 — DFS Cycle Detection

**Intuition**
Build the graph incrementally. Before adding each edge, check if the two endpoints are already connected via DFS. The first edge where they're already connected is the answer.

**Code**
```python
def findRedundantConnection(self, edges):
    from collections import defaultdict
    graph = defaultdict(set)
    def dfs(source, target, visited):
        if source == target: return True
        visited.add(source)
        for neighbor in graph[source]:
            if neighbor not in visited and dfs(neighbor, target, visited):
                return True
        return False
    for u, v in edges:
        if u in graph and v in graph and dfs(u, v, set()):
            return [u, v]
        graph[u].add(v)
        graph[v].add(u)
    return []
```

**Complexity**
- Time: O(n²) worst case. Space: O(n).

**When to use this approach**
- Best when: learning graph traversal. Union-Find is faster.
- Avoid when: n is large.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Union-Find | O(n·α(n)) | O(n) | Optimal |
| DFS | O(n²) | O(n) | Learning |

## Key Takeaway

Union-Find is the natural tool for incremental connectivity queries. When adding an edge creates a cycle (both endpoints already connected), Union-Find detects it in near-O(1) time. This problem is the textbook motivation for Union-Find.

## Related Problems

- [Number of Islands](../number-of-islands/) — #200
- [Find if Path Exists in Graph](../find-if-path-exists-in-graph/) — #1971
- [Min Cost to Connect All Points](../min-cost-to-connect-all-points/) — #1584
- [Course Schedule](../course-schedule/) — #207
