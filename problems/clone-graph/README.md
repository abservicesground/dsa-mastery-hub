# Clone Graph

**LeetCode #133** | Medium | Hash Table, Depth-First Search, Breadth-First Search, Graph

## Problem Statement

Given a reference to a node in a connected undirected graph, return a deep copy (clone) of the graph. Each node contains an integer value and a list of its neighbors.

The graph is represented using an adjacency list. Each node in the adjacency list is described by its value and its list of neighbors. The test cases guarantee that the graph is connected and that nodes can be visited starting from the given node.

**Constraints:**
- The number of nodes is in the range `[0, 100]`.
- `1 <= Node.val <= 100`
- Each node's value is unique (no two nodes share the same value).
- There are no repeated edges and no self-loops in the graph.
- The graph is connected, and all nodes can be reached from the given node.

---

## Examples

### Example 1

**Input:**
```
adjList = [[2,4],[1,3],[2,4],[1,3]]
```
**Output:** `[[2,4],[1,3],[2,4],[1,3]]`

**Trace:**
- The graph has 4 nodes. Node 1 connects to nodes 2 and 4. Node 2 connects to nodes 1 and 3. Node 3 connects to nodes 2 and 4. Node 4 connects to nodes 1 and 3.
- Start at node 1. Create clone of node 1, store in hashmap `{1: clone_1}`.
- Visit neighbor 2 — not yet cloned. Create clone of node 2, store `{1: clone_1, 2: clone_2}`. Recurse into node 2.
- Visit neighbor 1 from node 2 — already cloned. Wire `clone_2.neighbors.append(clone_1)`. Visit neighbor 3 — not yet cloned. Create clone of node 3, recurse.
- Visit neighbor 4 from node 3 — not yet cloned. Create clone of node 4, recurse.
- Node 4's neighbors (1 and 3) are both already cloned. Wire them and return.
- All clones are wired. Return `clone_1`.

### Example 2

**Input:**
```
adjList = [[]]
```
**Output:** `[[]]`

**Trace:**
- Single node with value 1 and no neighbors.
- Create clone of node 1. It has no neighbors to process.
- Return `clone_1`.

### Example 3

**Input:**
```
adjList = []
```
**Output:** `[]`

**Trace:**
- The input is `None` (empty graph). Return `None` immediately.

---

## Solutions

### Approach 1 — DFS with HashMap

**Intuition**

To deep-copy a graph, we need to create a new node for every original node and replicate every edge. The challenge is that nodes reference each other through their neighbor lists — if we naively follow neighbors, we could loop forever in a cycle. A hashmap mapping original nodes to their clones solves both problems at once: it tells us whether a node has already been cloned (avoiding infinite loops) and gives us the clone reference we need when wiring up neighbor lists. DFS naturally explores the full graph by recursing into each unvisited neighbor.

**Algorithm**

1. If the input node is `None`, return `None`.
2. Create a hashmap `old_to_new` to map each original node to its clone.
3. Define `dfs(node)`:
   - If `node` is already in `old_to_new`, return its clone (already processed).
   - Create a new clone node with `node.val` and store it in `old_to_new`.
   - For each neighbor of `node`, recursively call `dfs(neighbor)` and append the returned clone to the current clone's neighbor list.
   - Return the clone.
4. Call `dfs(input_node)` and return the result.

**Code**

```python
class Solution:
    def cloneGraph(self, node: 'Node') -> 'Node':
        if not node:
            return None

        old_to_new = {}  # maps original node -> cloned node

        def dfs(original: 'Node') -> 'Node':
            if original in old_to_new:
                return old_to_new[original]  # already cloned — return it

            clone = Node(original.val)       # create the clone
            old_to_new[original] = clone     # register before recursing (handles cycles)

            for neighbor in original.neighbors:
                clone.neighbors.append(dfs(neighbor))  # recursively clone neighbors

            return clone

        return dfs(node)
```

**Complexity**

- **Time: O(V + E)** — Every node is visited exactly once (`V` nodes), and every edge is traversed exactly once when wiring neighbors (`E` edges).
- **Space: O(V)** — The hashmap stores one entry per node, and the recursion stack can go up to `V` frames deep in the worst case (a graph shaped like a chain).

**When to use this approach**

- **Best when:** You want clean, concise code. The recursive DFS version is the most natural way to express graph cloning and is easy to reason about.
- **Avoid when:** The graph is very deep (long chain) and recursion depth is a concern — Python's default recursion limit is ~1000, which is fine for the constraint of 100 nodes but could be an issue in other contexts.

---

### Approach 2 — BFS with HashMap

**Intuition**

Same core idea — use a hashmap to map original nodes to clones — but use a queue instead of recursion. BFS processes nodes level by level: we clone the starting node, enqueue it, then repeatedly dequeue a node and wire up its neighbors. If a neighbor has not yet been cloned, we clone it and enqueue it. This avoids recursion entirely and guarantees we visit every node exactly once.

**Algorithm**

1. If the input node is `None`, return `None`.
2. Clone the starting node and store it in `old_to_new`.
3. Initialize a queue with the original starting node.
4. While the queue is not empty:
   - Dequeue a node `current`.
   - For each `neighbor` of `current`:
     - If `neighbor` is not in `old_to_new`, create its clone, store it, and enqueue `neighbor`.
     - Append `old_to_new[neighbor]` to `old_to_new[current].neighbors`.
5. Return `old_to_new[input_node]`.

**Code**

```python
from collections import deque

class Solution:
    def cloneGraph(self, node: 'Node') -> 'Node':
        if not node:
            return None

        old_to_new = {node: Node(node.val)}  # clone the starting node
        queue = deque([node])                # BFS frontier

        while queue:
            current = queue.popleft()

            for neighbor in current.neighbors:
                if neighbor not in old_to_new:
                    old_to_new[neighbor] = Node(neighbor.val)  # clone on first encounter
                    queue.append(neighbor)                     # enqueue for processing
                # Wire the cloned neighbor into the cloned current node
                old_to_new[current].neighbors.append(old_to_new[neighbor])

        return old_to_new[node]
```

**Complexity**

- **Time: O(V + E)** — Each node is enqueued and dequeued exactly once, and each edge is examined exactly once when wiring neighbors.
- **Space: O(V)** — The hashmap stores one clone per node, and the queue holds at most `V` nodes.

**When to use this approach**

- **Best when:** You want an iterative solution that avoids recursion. BFS is also a natural fit if you need to process nodes in level order or if the graph could be very deep.
- **Avoid when:** The graph is small and simple — DFS is slightly more concise and equally efficient.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| DFS with HashMap | O(V + E) | O(V) | Clean recursive code, most interview settings |
| BFS with HashMap | O(V + E) | O(V) | Iterative preference, very deep graphs |

---

## Key Takeaway

Clone Graph is the canonical example of the **old-to-new mapping pattern** for deep-copying a linked structure. The hashmap `old_to_new` serves a dual purpose: it acts as a visited set (preventing infinite loops in cyclic graphs) and as a lookup table (letting you wire cloned neighbors by referencing the clone of any original node in O(1)). This same pattern applies whenever you need to deep-copy a structure with internal cross-references — linked lists with random pointers (#138), N-ary trees, or any graph. The traversal method (DFS vs BFS) is interchangeable; the hashmap is the real insight.

---

## Related Problems

- **[138. Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/)** — Same old-to-new mapping pattern applied to a linked list where nodes have an extra random pointer.
- **[200. Number of Islands](https://leetcode.com/problems/number-of-islands/)** — Graph traversal (DFS/BFS) on an implicit grid graph; builds the same traversal intuition.
- **[261. Graph Valid Tree](https://leetcode.com/problems/graph-valid-tree/)** — Connectivity check on an undirected graph using DFS/BFS/Union-Find.
- **[323. Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/)** — Finding connected components, closely related graph traversal pattern.
- **[1485. Clone Binary Tree With Random Pointer](https://leetcode.com/problems/clone-binary-tree-with-random-pointer/)** — Deep-copy pattern extended to a binary tree with random pointers.
