# Course Schedule II (LeetCode #210)

## Problem Statement

There are `numCourses` courses labeled 0 to numCourses-1. You are given an array `prerequisites` where `prerequisites[i] = [a, b]` means you must take course b before course a. Return an ordering of courses you should take to finish all courses. If impossible (cycle exists), return an empty array. If multiple valid orderings exist, return any of them.

**Constraints:**
- 1 ≤ numCourses ≤ 2000
- 0 ≤ prerequisites.length ≤ numCourses × (numCourses - 1)

## Examples

**Example 1:**
```
Input: numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
Output: [0,1,2,3] or [0,2,1,3]

0 → 1 → 3
0 → 2 → 3
Take 0 first (no prereqs), then 1 and 2 (in either order), then 3.
```

**Example 2:**
```
Input: numCourses = 2, prerequisites = [[1,0],[0,1]]
Output: []

Cycle: 0 requires 1, 1 requires 0. Impossible.
```

## Solutions

### Approach 1 — BFS (Kahn's Algorithm)

**Intuition**
Process courses with zero in-degree first (no prerequisites). When a course is taken, decrement the in-degree of its dependents. If a dependent reaches zero in-degree, add it to the queue. If all courses are processed, we have a valid topological order.

**Algorithm**
1. Build adjacency list and in-degree array.
2. Enqueue all nodes with in-degree 0.
3. BFS: dequeue, add to order, decrement neighbors' in-degrees, enqueue any that reach 0.
4. If order length equals numCourses, return it; otherwise cycle exists.

**Code**
```python
def findOrder(self, numCourses, prerequisites):
    graph = defaultdict(list)
    in_degree = [0] * numCourses
    for c, p in prerequisites:
        graph[p].append(c)
        in_degree[c] += 1
    queue = deque(i for i in range(numCourses) if in_degree[i] == 0)
    order = []
    while queue:
        course = queue.popleft()
        order.append(course)
        for nei in graph[course]:
            in_degree[nei] -= 1
            if in_degree[nei] == 0:
                queue.append(nei)
    return order if len(order) == numCourses else []
```

**Complexity**
- Time: O(V + E) — each node and edge processed once.
- Space: O(V + E) — graph storage and queue.

**When to use this approach**
- Best when: you want an iterative solution that naturally produces the ordering. No recursion stack concerns.
- Avoid when: you prefer DFS for its elegance or need post-order for other uses.

---

### Approach 2 — DFS (Topological Sort)

**Intuition**
DFS with three-color marking: unvisited (white), in-progress (gray), completed (black). A back-edge to a gray node means a cycle. The reverse of the DFS post-order gives a topological ordering.

**Algorithm**
1. Build adjacency list.
2. DFS from each unvisited node. Mark gray on entry, black on exit.
3. If a gray node is revisited, cycle detected → return [].
4. Append to order on exit (post-order), then reverse at the end.

**Code**
```python
def findOrder(self, numCourses, prerequisites):
    graph = defaultdict(list)
    for c, p in prerequisites:
        graph[p].append(c)
    state = [0] * numCourses  # 0=unvisited, 1=in-progress, 2=done
    order = []
    has_cycle = [False]

    def dfs(node):
        if has_cycle[0]: return
        state[node] = 1
        for nei in graph[node]:
            if state[nei] == 1:
                has_cycle[0] = True; return
            if state[nei] == 0:
                dfs(nei)
        state[node] = 2
        order.append(node)

    for i in range(numCourses):
        if state[i] == 0: dfs(i)
    return [] if has_cycle[0] else order[::-1]
```

**Complexity**
- Time: O(V + E).
- Space: O(V + E) — graph plus recursion stack.

**When to use this approach**
- Best when: you're comfortable with DFS and need post-order for other algorithms.
- Avoid when: graph is deep enough to risk stack overflow (Kahn's is iterative).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| BFS (Kahn's) | O(V+E) | O(V+E) | Iterative, natural ordering |
| DFS Topological | O(V+E) | O(V+E) | Post-order applications |

## Key Takeaway

This is Course Schedule I (#207) extended to produce the actual ordering, not just detect if one exists. Kahn's algorithm is the most interview-friendly topological sort — it's iterative, the ordering comes out naturally, and cycle detection is built in (just check if all nodes were processed). The same technique applies to any dependency resolution problem: build systems, task scheduling, compilation order.

## Related Problems

- [Course Schedule](../course-schedule/) — #207 — Detect if ordering is possible
- [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) — #269 — Topological sort on character ordering
- [Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/) — #310 — BFS peeling
- [Parallel Courses](https://leetcode.com/problems/parallel-courses/) — #1136
- [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) — #329
