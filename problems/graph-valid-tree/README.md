# Graph Valid Tree (LeetCode #261)

## Problem Statement

Given n nodes labeled 0 to n-1 and a list of undirected edges, determine if these edges form a valid tree (connected, no cycles).

**Constraints:**
- 1 ≤ n ≤ 2000
- 0 ≤ edges.length ≤ 5000

## Examples

**Example 1:**
```
Input: n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]
Output: true
```

**Example 2:**
```
Input: n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]
Output: false (cycle between 1-2-3)
```

## Solutions

### Approach 1 — Union-Find

**Intuition**
A tree with n nodes has exactly n-1 edges and is connected. Use Union-Find: if any edge connects two already-connected nodes, there's a cycle. Also verify edge count.

**Code**
```python
def validTree(self, n, edges):
    if len(edges) != n - 1: return False
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv: return False
        parent[ru] = rv
    return True
```

**Complexity**
- Time: O(n × α(n)). Space: O(n).

**When to use this approach**
- Best when: clean union-find application.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Union-Find | O(n·α(n)) | O(n) | Only approach needed |

## Key Takeaway

A graph is a valid tree if and only if it has exactly n-1 edges and no cycles (or equivalently, n-1 edges and is connected). The edge count check `len(edges) != n - 1` is a fast initial filter before running Union-Find for cycle detection.

## Related Problems

- [Redundant Connection](../redundant-connection/) — #684
- [Number of Connected Components](../number-of-connected-components-in-an-undirected-graph/) — #323
- [Course Schedule](../course-schedule/) — #207
