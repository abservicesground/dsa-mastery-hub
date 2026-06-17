# Evaluate Division (LeetCode #399)

## Problem Statement

Given equations like a/b = 2.0, answer queries like a/c. Return -1.0 if unknown.

## Solutions

### Approach 1 — BFS on Weighted Graph

**Intuition:** Build a graph where edge a→b has weight a/b. For query a/c, BFS from a to c, multiplying edge weights.

**Code**
```python
def calcEquation(self, equations, values, queries):
    from collections import defaultdict, deque
    graph = defaultdict(dict)
    for (a, b), v in zip(equations, values):
        graph[a][b] = v
        graph[b][a] = 1.0 / v
    def bfs(src, dst):
        if src not in graph or dst not in graph: return -1.0
        if src == dst: return 1.0
        visited = {src}
        queue = deque([(src, 1.0)])
        while queue:
            node, product = queue.popleft()
            for neighbor, weight in graph[node].items():
                if neighbor == dst: return product * weight
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, product * weight))
        return -1.0
    return [bfs(a, b) for a, b in queries]
```

**Complexity:** Time O(Q × (V+E)), Space O(V+E).

## Related Problems
- [Clone Graph](../clone-graph/) — #133
- [Number of Provinces](../number-of-provinces/) — #547
