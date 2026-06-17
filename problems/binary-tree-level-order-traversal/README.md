# Binary Tree Level Order Traversal

**LeetCode #102** | Medium | Tree, Breadth-First Search, Binary Tree

## Problem Statement

Given the `root` of a binary tree, return the level order traversal of its nodes' values -- that is, collect node values level by level from left to right, returning a list of lists where each inner list contains all values at one depth.

**Constraints:**
- `0 <= number of nodes <= 2000`
- `-1000 <= Node.val <= 1000`

---

## Examples

### Example 1

**Input:** `root = [3, 9, 20, null, null, 15, 7]`
**Output:** `[[3], [9, 20], [15, 7]]`

**Trace:**
```
        3            Level 0: [3]
       / \
      9   20         Level 1: [9, 20]
         / \
        15   7       Level 2: [15, 7]
```
- Level 0: queue starts with [3]. Dequeue 3, record it. Enqueue children 9 and 20.
- Level 1: queue is [9, 20] (length 2). Dequeue 9 (no children), then 20 (enqueue 15 and 7). Record [9, 20].
- Level 2: queue is [15, 7] (length 2). Dequeue 15 and 7 (both are leaves). Record [15, 7].
- Queue is empty. Return [[3], [9, 20], [15, 7]].

### Example 2

**Input:** `root = [1]`
**Output:** `[[1]]`

**Trace:**
```
    1               Level 0: [1]
```
- Level 0: queue starts with [1]. Dequeue 1 (no children). Record [1].
- Queue is empty. Return [[1]].

### Example 3

**Input:** `root = []`
**Output:** `[]`

**Trace:**
- The tree is empty (`root` is `None`). Return an empty list immediately.

---

## Solutions

### Approach 1 -- BFS with Queue (Standard Level-by-Level)

**Intuition**

Level order traversal is the textbook application of breadth-first search on a tree. The key technique is using `len(queue)` at the start of each iteration to know how many nodes belong to the current level. You dequeue exactly that many nodes, collect their values, and enqueue their children -- those children form the next level. This naturally groups nodes by depth without needing any extra bookkeeping.

**Algorithm**

1. If `root` is `None`, return an empty list.
2. Initialize a deque with `root` and an empty result list.
3. While the queue is not empty:
   - Record `level_size = len(queue)` -- the number of nodes at this level.
   - Create an empty list `current_level` for this level's values.
   - Loop `level_size` times:
     - Dequeue a node from the front.
     - Append its value to `current_level`.
     - If the node has a left child, enqueue it.
     - If the node has a right child, enqueue it.
   - Append `current_level` to the result.
4. Return the result.

**Code**

```python
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            level_size = len(queue)       # nodes at this depth
            current_level = []

            for _ in range(level_size):
                node = queue.popleft()
                current_level.append(node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(current_level)

        return result
```

**Complexity**

- **Time: O(n)** -- Every node is enqueued and dequeued exactly once, where n is the total number of nodes.
- **Space: O(n)** -- The queue holds at most one level at a time. For a complete binary tree the widest level has roughly n/2 nodes, so worst-case queue size is O(n). The output list also stores all n values.

**When to use this approach**

- **Best when:** You need nodes grouped by level, which is exactly what this problem asks for. This is the standard interview answer and the most intuitive mapping of "level order" to code.
- **Avoid when:** There is no real downside for this problem. The only scenario where you might prefer DFS is if recursion feels more natural to you or if you want to avoid importing deque.

---

### Approach 2 -- DFS with Level Tracking (Recursive)

**Intuition**

A less obvious approach is to use depth-first search while tracking the current depth. As you recurse, pass the depth as a parameter. If the result list does not yet have an entry for this depth, create a new sub-list. Then append the current node's value to the sub-list at index `depth`. Because DFS visits the left child before the right child at every node, values within each level are still collected left-to-right.

**Algorithm**

1. Initialize an empty result list.
2. Define a helper `dfs(node, depth)`:
   - If `node` is `None`, return.
   - If `depth == len(result)`, a new level has been reached -- append an empty list to `result`.
   - Append `node.val` to `result[depth]`.
   - Recurse on `node.left` with `depth + 1`.
   - Recurse on `node.right` with `depth + 1`.
3. Call `dfs(root, 0)`.
4. Return `result`.

**Code**

```python
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result = []

        def dfs(node, depth):
            if not node:
                return

            # First time reaching this depth -- create a new level list
            if depth == len(result):
                result.append([])

            result[depth].append(node.val)

            dfs(node.left, depth + 1)   # recurse left first for L-to-R order
            dfs(node.right, depth + 1)

        dfs(root, 0)
        return result
```

**Complexity**

- **Time: O(n)** -- Every node is visited exactly once during the DFS traversal.
- **Space: O(h + n)** -- The recursion stack uses O(h) space where h is the tree height (worst case O(n) for a skewed tree, O(log n) for a balanced tree). The output list stores all n values.

**When to use this approach**

- **Best when:** You want to demonstrate versatility by showing a DFS solution to a problem that seems inherently BFS. Also useful if the interviewer asks for a recursive approach or if you want to avoid using a queue data structure.
- **Avoid when:** The tree is extremely deep (millions of levels), which could overflow the call stack. BFS does not have this risk. For this problem's constraint of at most 2000 nodes, stack overflow is not a concern.

---

## Approach Comparison

| Approach | Time | Space | Traversal | Best For |
|---|---|---|---|---|
| BFS with Queue | O(n) | O(n) | Level-order (iterative) | Standard answer, naturally groups by level |
| DFS with Level Tracking | O(n) | O(h + n) | Preorder (recursive) | Showing versatility, no queue needed |

---

## Key Takeaway

The core technique in BFS level-order traversal is **using `len(queue)` to delimit levels**. Before processing any node in a level, snapshot the queue size -- that tells you exactly how many nodes belong to the current depth. This pattern recurs in many tree problems (zigzag traversal, right side view, average of levels). The DFS alternative reveals an important insight: **any traversal order works for level grouping as long as you track depth**, because appending to `result[depth]` is order-independent within a single left-before-right DFS.

---

## Related Problems

- **[107. Binary Tree Level Order Traversal II](https://leetcode.com/problems/binary-tree-level-order-traversal-ii/)** -- Same traversal but return levels bottom-up (reverse the result).
- **[103. Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/)** -- Alternate left-to-right and right-to-left at each level.
- **[199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/)** -- Return only the last node of each level, a direct BFS variation.
- **[637. Average of Levels in Binary Tree](https://leetcode.com/problems/average-of-levels-in-binary-tree/)** -- Compute the mean at each level using the same `len(queue)` pattern.
- **[104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)** -- Foundational tree traversal that builds toward this problem.
