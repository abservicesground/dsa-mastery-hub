# Cheapest Flights Within K Stops (LeetCode #787)

## Problem Statement

Given n cities connected by flights `[from, to, price]`, find the cheapest price from `src` to `dst` with at most `k` stops. Return -1 if no such route exists.

**Constraints:**
- 1 ≤ n ≤ 100
- 0 ≤ flights.length ≤ n(n-1)/2
- 0 ≤ src, dst, k < n

## Examples

**Example 1:**
```
Input: n=4, flights=[[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src=0, dst=3, k=1
Output: 700
Route: 0→1→3 costs 700 (1 stop)
```

## Solutions

### Approach 1 — Bellman-Ford (K+1 iterations)

**Intuition**
Run Bellman-Ford for exactly k+1 iterations (k stops = k+1 edges). Each iteration relaxes all edges. Use a copy of the previous iteration's distances to avoid cascading updates within one iteration.

**Code**
```python
def findCheapestPrice(self, n, flights, src, dst, k):
    prices = [float('inf')] * n
    prices[src] = 0
    for _ in range(k + 1):
        temp = prices[:]
        for u, v, w in flights:
            if prices[u] + w < temp[v]:
                temp[v] = prices[u] + w
        prices = temp
    return prices[dst] if prices[dst] != float('inf') else -1
```

**Complexity**
- Time: O(k × E). Space: O(n).

**When to use this approach**
- Best when: clean, handles the k-stops constraint naturally.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Bellman-Ford | O(k·E) | O(n) | Only approach needed |

## Key Takeaway

Bellman-Ford's i-th iteration finds shortest paths using at most i edges — this directly maps to "at most k stops = k+1 edges." The key is copying the distance array before each iteration to prevent using paths with too many edges in one pass.

## Related Problems

- [Network Delay Time](../network-delay-time/) — #743 — Dijkstra/Bellman-Ford
- [Min Cost to Connect All Points](../min-cost-to-connect-all-points/) — #1584
