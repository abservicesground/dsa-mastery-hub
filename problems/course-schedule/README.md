# Course Schedule

**LeetCode #207** | Medium | Depth-First Search, Breadth-First Search, Graph, Topological Sort

## Problem Statement

Given `numCourses` courses labeled `0` to `numCourses - 1`, and an array `prerequisites` where `prerequisites[i] = [a, b]` means you must complete course `b` before taking course `a`, determine if it is possible to finish all courses. This is equivalent to detecting whether a directed graph (courses as nodes, prerequisites as edges) contains a cycle. If a cycle exists, you cannot complete all courses; otherwise, a valid ordering exists and you can.

**Constraints:**
- `1 <= numCourses <= 2000`
- `0 <= prerequisites.length <= 5000`
- `prerequisites[i].length == 2`
- `0 <= a, b < numCourses`
- All prerequisite pairs are unique

---

## Examples

### Example 1

**Input:**
```
numCourses = 2
prerequisites = [[1, 0]]
```
**Output:** `true`

**Trace:**
- Build adjacency list: `{0: [1]}` — course 0 must be taken before course 1.
- Start DFS from course 0. Mark 0 as VISITING.
  - Visit neighbor 1. Mark 1 as VISITING.
  - Course 1 has no neighbors. Mark 1 as VISITED. Backtrack.
- Mark 0 as VISITED.
- Start DFS from course 1 — already VISITED, skip.
- No cycle found. Return `true`.

### Example 2

**Input:**
```
numCourses = 2
prerequisites = [[1, 0], [0, 1]]
```
**Output:** `false`

**Trace:**
- Build adjacency list: `{0: [1], 1: [0]}` — circular dependency.
- Start DFS from course 0. Mark 0 as VISITING.
  - Visit neighbor 1. Mark 1 as VISITING.
  - Visit neighbor 0. Course 0 is VISITING (still on the current path) — cycle detected!
- Return `false`.

### Example 3

**Input:**
```
numCourses = 4
prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
```
**Output:** `true`

**Trace:**
- Adjacency list: `{0: [1, 2], 1: [3], 2: [3]}`.
- DFS from 0 → 1 → 3 (no neighbors, mark VISITED) → back to 1 (VISITED) → back to 0 → 2 → 3 (already VISITED, skip) → 2 VISITED → 0 VISITED.
- Courses 1, 2, 3 already visited when their turn comes. No cycle. Return `true`.
- One valid completion order: 0, 1, 2, 3 (or 0, 2, 1, 3).

---

## Solutions

### Approach 1 — DFS with Cycle Detection (3-State Coloring)

**Intuition**

Model the courses and prerequisites as a directed graph. To check if all courses can be finished, we need to verify the graph has no cycle. We use DFS with three states per node: UNVISITED (not yet touched), VISITING (on the current DFS path), and VISITED (fully explored). If DFS reaches a node that is in the VISITING state, we have found a back edge, which means a cycle exists. This is the baseline approach from Gregory Hogg.

**Algorithm**

1. Build an adjacency list from `prerequisites`: for each `[a, b]`, add `a` to the neighbor list of `b` (course `b` points to course `a`).
2. Create a `state` array of size `numCourses`, initialized to UNVISITED (0).
3. For each course `i` from `0` to `numCourses - 1`:
   - If `state[i]` is UNVISITED, call `dfs(i)`.
4. `dfs(node)`:
   - Set `state[node] = VISITING` (1).
   - For each neighbor of `node`:
     - If the neighbor is VISITING — cycle detected, return `false`.
     - If the neighbor is UNVISITED — recurse; if it returns `false`, propagate `false`.
   - Set `state[node] = VISITED` (2).
   - Return `true`.
5. If all DFS calls complete without detecting a cycle, return `true`.

**Code**

```python
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjacency = [[] for _ in range(numCourses)]
        for course, prereq in prerequisites:
            adjacency[prereq].append(course)

        UNVISITED, VISITING, VISITED = 0, 1, 2
        state = [UNVISITED] * numCourses

        def dfs(node: int) -> bool:
            state[node] = VISITING
            for neighbor in adjacency[node]:
                if state[neighbor] == VISITING:
                    return False           # back edge — cycle detected
                if state[neighbor] == UNVISITED and not dfs(neighbor):
                    return False           # cycle found deeper in the path
            state[node] = VISITED
            return True

        for course in range(numCourses):
            if state[course] == UNVISITED and not dfs(course):
                return False
        return True
```

**Complexity**

- **Time: O(V + E)** — Each node is visited exactly once and each edge is examined exactly once, where V = `numCourses` and E = `len(prerequisites)`.
- **Space: O(V + E)** — The adjacency list stores all edges, and the recursion stack can go up to V deep in the worst case (a chain of courses).

**When to use this approach**

- **Best when:** You want a clean, intuitive solution that directly maps to the concept of "is there a cycle?" The 3-state coloring is a standard graph technique and translates well to interview discussions.
- **Avoid when:** The graph could be a very long chain (deep recursion), or you prefer an iterative approach with a clearer "ordering" output.

---

### Approach 2 — BFS Topological Sort (Kahn's Algorithm)

**Intuition**

Instead of looking for cycles, we try to construct a valid topological ordering. Start with all courses that have no prerequisites (in-degree 0). Remove them from the graph, which may free up additional courses whose prerequisites are now all satisfied. If we can process all courses this way, no cycle exists. If some courses remain unprocessed, they are trapped in a cycle.

**Algorithm**

1. Build an adjacency list and compute the in-degree of every node.
2. Initialize a queue with all nodes whose in-degree is 0 (courses with no prerequisites).
3. While the queue is not empty:
   - Dequeue a course. Increment a `processed` counter.
   - For each neighbor of that course, decrement its in-degree. If the in-degree drops to 0, enqueue it.
4. If `processed == numCourses`, return `true` (all courses can be completed). Otherwise, return `false` (a cycle prevents some courses from ever reaching in-degree 0).

**Code**

```python
from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjacency = [[] for _ in range(numCourses)]
        in_degree = [0] * numCourses

        for course, prereq in prerequisites:
            adjacency[prereq].append(course)
            in_degree[course] += 1

        queue = deque()
        for course in range(numCourses):
            if in_degree[course] == 0:
                queue.append(course)           # no prerequisites — ready to take

        processed = 0
        while queue:
            current = queue.popleft()
            processed += 1                     # this course can be completed
            for neighbor in adjacency[current]:
                in_degree[neighbor] -= 1       # one fewer prerequisite remaining
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)      # all prerequisites now satisfied

        return processed == numCourses         # true if every course was reached
```

**Complexity**

- **Time: O(V + E)** — Each node is enqueued and dequeued exactly once, and each edge is used exactly once to decrement in-degrees.
- **Space: O(V + E)** — The adjacency list stores all edges, the in-degree array is size V, and the queue holds at most V nodes.

**When to use this approach**

- **Best when:** You also need a valid course ordering (topological order), not just a yes/no answer. Kahn's algorithm naturally produces the ordering as a side effect. It is also iterative, avoiding recursion depth concerns.
- **Avoid when:** You only need cycle detection and find DFS more intuitive. Both approaches have identical time and space complexity.

---

## Approach Comparison

| Approach | Time | Space | Produces Order? | Style |
|---|---|---|---|---|
| DFS (3-State Coloring) | O(V + E) | O(V + E) | Not directly (needs post-order reversal) | Recursive |
| BFS (Kahn's Algorithm) | O(V + E) | O(V + E) | Yes, naturally | Iterative |

---

## Key Takeaway

Determining whether all courses can be finished is equivalent to asking whether the prerequisite graph is a **DAG (Directed Acyclic Graph)**. A directed graph is a DAG if and only if it has a valid topological ordering, which exists if and only if the graph has no cycle. So **cycle detection and topological sort feasibility are two sides of the same coin**: DFS checks directly for back edges (cycles), while Kahn's algorithm tries to build the ordering and reports failure if a cycle blocks it. Recognizing this equivalence lets you pick the right tool — DFS for a quick cycle check, BFS/Kahn's when you also need the ordering itself.

---

## Related Problems

- **[210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)** — Same graph, but return an actual valid course ordering (topological sort) instead of just true/false.
- **[269. Alien Dictionary](https://leetcode.com/problems/alien-dictionary/)** — Build a directed graph from character ordering constraints, then topological sort to find the alphabet order.
- **[310. Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/)** — Iterative leaf-removal (similar to Kahn's peeling) to find graph centers.
- **[802. Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/)** — Identify all nodes not part of any cycle using the same 3-state DFS coloring.
- **[1462. Course Schedule IV](https://leetcode.com/problems/course-schedule-iv/)** — Prerequisite reachability queries on the same course graph, combining topological sort with transitive closure.
