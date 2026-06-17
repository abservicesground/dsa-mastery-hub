# Find if Path Exists in Graph (LeetCode #1971)

## Problem Statement

Given a bi-directional graph with n vertices (0 to n-1) and an array `edges`, determine if there is a valid path from `source` to `destination`.

**Constraints:**
- 1 ≤ n ≤ 2 × 10⁵
- 0 ≤ edges.length ≤ 2 × 10⁵
- 0 ≤ source, destination ≤ n - 1

## Examples

**Example 1:**
```
Input: n = 3, edges = [[0,1],[1,2],[2,0]], source = 0, destination = 2
Output: true
Path: 0 → 1 → 2
```

## Solutions

### Approach 1 — BFS

**Intuition**
Build an adjacency list, then BFS from source. If we reach destination, return true.

**Code**
```python
def validPath(self, n, edges, source, destination):
    from collections import defaultdict, deque
    if source == destination: return True
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    visited = {source}
    queue = deque([source])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor == destination: return True
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return False
```

**Complexity**
- Time: O(V + E). Space: O(V + E).

**When to use this approach**
- Best when: standard graph traversal.

---

### Approach 2 — Union-Find

**Intuition**
Union all edges. Check if source and destination have the same root.

**Code**
```python
def validPath(self, n, edges, source, destination):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        parent[find(a)] = find(b)
    for u, v in edges:
        union(u, v)
    return find(source) == find(destination)
```

**Complexity**
- Time: O(E × α(n)) ≈ O(E). Space: O(n).

**When to use this approach**
- Best when: many connectivity queries on the same graph.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| BFS | O(V+E) | O(V+E) | Single query, path finding |
| Union-Find | O(E·α(n)) | O(n) | Multiple connectivity queries |

## Key Takeaway

Graph connectivity is the most basic graph problem. BFS/DFS answer "is there a path?" while Union-Find answers "are they connected?" without constructing the path. For single queries both work; for repeated queries on a static graph, Union-Find is more efficient.

## Related Problems

- [Number of Islands](../number-of-islands/) — #200
- [Clone Graph](../clone-graph/) — #133
- [Course Schedule](../course-schedule/) — #207
- [Number of Connected Components](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) — #323
