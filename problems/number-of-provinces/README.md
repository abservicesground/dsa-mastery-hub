# Number of Provinces (LeetCode #547)

## Problem Statement

Given an n×n adjacency matrix `isConnected`, return the number of provinces (connected components).

## Solutions

### Approach 1 — Union-Find

**Code**
```python
def findCircleNum(self, isConnected):
    n = len(isConnected)
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    count = n
    for i in range(n):
        for j in range(i+1, n):
            if isConnected[i][j]:
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[ri] = rj; count -= 1
    return count
```

**Complexity:** Time O(n²·α(n)), Space O(n).

## Related Problems
- [Number of Islands](../number-of-islands/) — #200
- [Number of Connected Components](../number-of-connected-components-in-an-undirected-graph/) — #323
