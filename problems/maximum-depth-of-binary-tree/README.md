# Maximum Depth of Binary Tree

**LeetCode #104** | Easy | Tree, Depth-First Search, Breadth-First Search, Binary Tree

## Problem Statement

Given the `root` of a binary tree, return its maximum depth. The maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

**Constraints:**
- `0 <= number of nodes <= 10^4`
- `-100 <= Node.val <= 100`

---

## Examples

### Example 1

**Input:** `root = [3, 9, 20, null, null, 15, 7]`
**Output:** `3`

**Trace:**
```
        3            depth 1
       / \
      9   20         depth 2
         / \
        15   7       depth 3
```
- Start at root (3): recurse into left child (9) and right child (20).
- Node 9 is a leaf: left and right are both `None`, so its depth contribution is 1.
- Node 20: recurse into left child (15) and right child (7).
- Nodes 15 and 7 are both leaves, each contributing depth 1.
- Depth at node 20 = 1 + max(1, 1) = 2.
- Depth at root (3) = 1 + max(1, 2) = 3.

### Example 2

**Input:** `root = [1, null, 2]`
**Output:** `2`

**Trace:**
```
      1              depth 1
       \
        2            depth 2
```
- Start at root (1): left child is `None` (depth 0), right child is node 2.
- Node 2 is a leaf: depth contribution is 1.
- Depth at root (1) = 1 + max(0, 1) = 2.

### Example 3

**Input:** `root = []`
**Output:** `0`

**Trace:**
- The tree is empty (`root` is `None`). Return 0 immediately.

---

## Solutions

### Approach 1 -- Recursive DFS

**Intuition**

The maximum depth of a binary tree follows a natural recursive definition: the depth of any node equals 1 (for the node itself) plus the maximum depth of its two subtrees. This maps directly to a recursive function. The base case is a null node, which has depth 0. This is the approach most interviewers expect first because it mirrors the problem's recursive structure in just a few lines.

**Algorithm**

1. If `root` is `None`, return `0` (base case: an empty tree has depth 0).
2. Recursively compute the maximum depth of the left subtree.
3. Recursively compute the maximum depth of the right subtree.
4. Return `1 + max(left_depth, right_depth)`.

**Code**

```python
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        return 1 + max(left_depth, right_depth)
```

**Complexity**

- **Time: O(n)** -- Every node is visited exactly once, where n is the total number of nodes.
- **Space: O(h)** -- The recursion stack grows to the height of the tree. In the worst case (a completely skewed tree), h = n, so space is O(n). For a balanced tree, h = log n.

**When to use this approach**

- **Best when:** You want the simplest, most elegant solution. This is the default interview answer and the easiest to write correctly under pressure.
- **Avoid when:** The tree is extremely deep (potentially millions of levels), which could overflow the call stack. For the given constraint of at most 10^4 nodes, this is not a concern.

---

### Approach 2 -- Iterative BFS with Queue

**Intuition**

Instead of thinking recursively, we can count depth level by level. Using breadth-first search, we process all nodes at one depth before moving to the next. Each time we finish a level, we increment a depth counter. When the queue is empty, the counter holds the maximum depth. This approach is especially natural if you already need level-order information.

**Algorithm**

1. If `root` is `None`, return `0`.
2. Initialize a queue (using `collections.deque`) with `root` and set `depth = 0`.
3. While the queue is not empty:
   - Increment `depth` by 1.
   - Record the current queue size (number of nodes at this level).
   - Dequeue all nodes at the current level, enqueueing their non-null children.
4. Return `depth`.

**Code**

```python
from collections import deque

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        queue = deque([root])
        depth = 0

        while queue:
            depth += 1
            level_size = len(queue)  # number of nodes at this depth

            for _ in range(level_size):
                node = queue.popleft()

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return depth
```

**Complexity**

- **Time: O(n)** -- Every node is dequeued and processed exactly once.
- **Space: O(w)** -- The queue holds at most one level of the tree at a time, where w is the maximum width. For a complete binary tree, the widest level has roughly n/2 nodes, so worst-case space is O(n).

**When to use this approach**

- **Best when:** You want an iterative solution that avoids recursion, or when the problem also asks for level-order information (e.g., values at each depth). BFS naturally counts levels, making the depth calculation straightforward.
- **Avoid when:** The tree is very wide but shallow, making the queue large. Also slightly more code than the recursive version, so it is not the fastest to write in an interview.

---

### Approach 3 -- Iterative DFS with Stack

**Intuition**

This is the iterative counterpart of the recursive DFS. Instead of the implicit call stack, we use an explicit stack where each entry stores both a node and its depth. As we traverse depth-first, we track the maximum depth seen so far. This gives us DFS behavior with explicit control over memory, and the space usage is proportional to the tree height rather than its width.

**Algorithm**

1. If `root` is `None`, return `0`.
2. Initialize a stack with the tuple `(root, 1)` and set `max_depth = 0`.
3. While the stack is not empty:
   - Pop a `(node, current_depth)` pair.
   - Update `max_depth = max(max_depth, current_depth)`.
   - If the node has a left child, push `(left, current_depth + 1)`.
   - If the node has a right child, push `(right, current_depth + 1)`.
4. Return `max_depth`.

**Code**

```python
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        stack = [(root, 1)]  # each entry is (node, depth_of_that_node)
        max_depth = 0

        while stack:
            node, current_depth = stack.pop()

            max_depth = max(max_depth, current_depth)

            if node.left:
                stack.append((node.left, current_depth + 1))
            if node.right:
                stack.append((node.right, current_depth + 1))

        return max_depth
```

**Complexity**

- **Time: O(n)** -- Every node is popped and processed exactly once.
- **Space: O(h)** -- The stack holds at most h nodes at a time (one path from root to a leaf), where h is the tree height. Worst case O(n) for a skewed tree, O(log n) for a balanced tree.

**When to use this approach**

- **Best when:** You want iterative depth-first traversal with space proportional to the tree height rather than its width. This is often more memory-efficient than BFS for deep, narrow trees.
- **Avoid when:** The tree is balanced and you have no reason to avoid recursion -- the recursive version is simpler and has the same complexity.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Recursive DFS | O(n) | O(h) | Simplicity, interview default |
| Iterative BFS (Queue) | O(n) | O(w) | Level-order needs, avoiding stack overflow |
| Iterative DFS (Stack) | O(n) | O(h) | Iterative depth-first, deep narrow trees |

---

## Key Takeaway

Maximum depth is the canonical example of a **bottom-up recursive computation** on a tree: each node's answer depends on the answers from its children. The pattern -- recurse on both subtrees, combine results, add the current node's contribution -- appears in dozens of tree problems (diameter, height-balanced check, path sum). Recognizing this "compute from leaves upward" template and knowing how to convert it to iterative BFS (count levels) or iterative DFS (track depth alongside each node) gives you three interchangeable tools for any depth-related tree question.

---

## Related Problems

- **[111. Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/)** -- The mirror problem: find the shallowest leaf instead of the deepest.
- **[110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/)** -- Uses the same recursive depth computation to check if subtree heights differ by more than 1.
- **[226. Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/)** -- Another fundamental recursive tree traversal that applies a local operation at every node.
- **[102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)** -- BFS on a tree, directly related to Approach 2.
- **[543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/)** -- Extends the depth concept: the diameter passes through a node whose left-depth + right-depth is maximized.
