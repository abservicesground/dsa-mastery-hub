# Number of Connected Components in an Undirected Graph (LeetCode #323)

## Problem Statement

Given n nodes labeled 0 to n-1 and a list of undirected edges, find the number of connected components.

**Constraints:**
- 1 ≤ n ≤ 2000
- 0 ≤ edges.length ≤ 5000

## Examples

**Example 1:**
```
Input: n = 5, edges = [[0,1],[1,2],[3,4]]
Output: 2
Components: {0,1,2} and {3,4}
```

## Solutions

### Approach 1 — Union-Find

**Intuition**
Start with n components. For each edge, union the two nodes. Each successful union reduces the component count by 1.

**Code**
```python
def countComponents(self, n, edges):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    components = n
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            components -= 1
    return components
```

**Complexity**
- Time: O(E × α(n)). Space: O(n).

---

### Approach 2 — DFS

**Code**
```python
def countComponents(self, n, edges):
    from collections import defaultdict
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    visited = set()
    count = 0
    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
    for i in range(n):
        if i not in visited:
            dfs(i)
            count += 1
    return count
```

**Complexity**
- Time: O(V + E). Space: O(V + E).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Union-Find | O(E·α(n)) | O(n) | Incremental connectivity |
| DFS | O(V+E) | O(V+E) | Simple graph traversal |

## Key Takeaway

Counting connected components is a fundamental graph operation. Union-Find is ideal when edges arrive incrementally. DFS/BFS is simpler when the full graph is available upfront.

## Related Problems

- [Number of Islands](../number-of-islands/) — #200
- [Redundant Connection](../redundant-connection/) — #684
- [Find if Path Exists in Graph](../find-if-path-exists-in-graph/) — #1971
