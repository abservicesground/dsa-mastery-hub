# Reconstruct Itinerary (LeetCode #332)

## Problem Statement

Given a list of airline tickets `[from, to]`, reconstruct the itinerary starting from "JFK". Use all tickets exactly once. If multiple valid itineraries exist, return the one with the smallest lexical order.

**Constraints:**
- 1 ≤ tickets.length ≤ 300
- tickets[i].length == 2
- All airports are 3 uppercase letters

## Examples

**Example 1:**
```
Input: tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
Output: ["JFK","MUC","LHR","SFO","SJC"]
```

## Solutions

### Approach 1 — Hierholzer's Algorithm (Eulerian Path)

**Intuition**
This is finding an Eulerian path (visiting every edge exactly once). Use Hierholzer's algorithm: DFS from "JFK", always choosing the lexicographically smallest neighbor. When stuck (no more edges from current node), add to result in reverse.

**Code**
```python
def findItinerary(self, tickets):
    from collections import defaultdict
    graph = defaultdict(list)
    for src, dst in sorted(tickets, reverse=True):
        graph[src].append(dst)
    route = []
    def dfs(airport):
        while graph[airport]:
            dfs(graph[airport].pop())
        route.append(airport)
    dfs("JFK")
    return route[::-1]
```

**Complexity**
- Time: O(E log E) for sorting + O(E) for DFS. Space: O(E).

**When to use this approach**
- Best when: always — Hierholzer's is the standard algorithm for Eulerian paths.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Hierholzer's | O(E log E) | O(E) | Only approach needed |

## Key Takeaway

The trick is sorting in reverse and using `pop()` — this gives us lexicographic order. The post-order DFS (adding to result after exhausting all edges) correctly handles the Eulerian path construction. Reversing at the end gives the actual order.

## Related Problems

- [Course Schedule II](../course-schedule-ii/) — #210 — Topological sort
- [Course Schedule](../course-schedule/) — #207
