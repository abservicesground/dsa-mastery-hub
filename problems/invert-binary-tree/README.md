# Invert Binary Tree

**LeetCode #226** | Easy | Tree, Depth-First Search, Breadth-First Search, Binary Tree

## Problem Statement

Given the `root` of a binary tree, invert the tree (mirror it) and return its root. Inverting means swapping every node's left and right children, recursively, so the resulting tree is a mirror image of the original.

**Constraints:**
- `0 <= number of nodes <= 100`
- `-100 <= Node.val <= 100`

---

## Examples

### Example 1

**Input:** `root = [4, 2, 7, 1, 3, 6, 9]`
**Output:** `[4, 7, 2, 9, 6, 3, 1]`

**Trace:**
```
        4                    4
       / \                  / \
      2   7      -->       7   2
     / \ / \              / \ / \
    1  3 6  9            9  6 3  1
```
- Start at root (4): swap children 2 and 7.
- Recurse into node 7 (originally 2): swap children 1 and 3.
- Recurse into node 2 (originally 7): swap children 6 and 9.
- Leaf nodes have no children to swap, so recursion bottoms out.

### Example 2

**Input:** `root = [2, 1, 3]`
**Output:** `[2, 3, 1]`

**Trace:**
```
      2              2
     / \    -->     / \
    1   3          3   1
```
- Start at root (2): swap children 1 and 3.
- Both children are leaves, so no further swaps are needed.

### Example 3

**Input:** `root = []`
**Output:** `[]`

**Trace:**
- The tree is empty (`root` is `None`). Return `None` immediately.

---

## Solutions

### Approach 1 -- Recursive DFS

**Intuition**

Inverting a binary tree is a natural recursive problem. To mirror the entire tree, you just need to swap each node's left and right children, then recursively invert the subtrees. The base case is a null node, which is already "inverted." This is the approach most interviewers expect you to reach first because it directly mirrors the problem's recursive structure.

**Algorithm**

1. If `root` is `None`, return `None` (base case).
2. Swap `root.left` and `root.right` using tuple unpacking.
3. Recursively call `invertTree` on the new `root.left` (which was originally the right child).
4. Recursively call `invertTree` on the new `root.right` (which was originally the left child).
5. Return `root`.

**Code**

```python
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        # Swap the two children of the current node
        root.left, root.right = root.right, root.left

        # Recursively invert both subtrees
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root
```

**Complexity**

- **Time: O(n)** -- Every node is visited exactly once, where n is the total number of nodes.
- **Space: O(h)** -- The recursion stack grows to the height of the tree. In the worst case (a completely skewed tree), h = n, so space is O(n). For a balanced tree, h = log n.

**When to use this approach**

- **Best when:** You want the simplest, most readable solution. This is the default interview answer and the easiest to write correctly under pressure.
- **Avoid when:** The tree is extremely deep (potentially millions of levels), which could overflow the call stack. In practice, the constraint of at most 100 nodes makes this a non-issue here.

---

### Approach 2 -- Iterative BFS with Queue

**Intuition**

Instead of relying on the call stack, we can traverse the tree level by level using a queue (breadth-first search). At each node, swap its children and enqueue them. This processes every node without recursion and visits nodes in level order, which can be useful if you also need to inspect the tree layer by layer.

**Algorithm**

1. If `root` is `None`, return `None`.
2. Initialize a queue (using `collections.deque`) with `root`.
3. While the queue is not empty:
   - Dequeue a node.
   - Swap its `left` and `right` children.
   - If the new `left` child exists, enqueue it.
   - If the new `right` child exists, enqueue it.
4. Return `root`.

**Code**

```python
from collections import deque

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        queue = deque([root])  # BFS queue seeded with the root

        while queue:
            node = queue.popleft()  # process nodes in level order

            # Swap children of the current node
            node.left, node.right = node.right, node.left

            # Enqueue non-null children for processing
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return root
```

**Complexity**

- **Time: O(n)** -- Every node is dequeued and processed exactly once.
- **Space: O(w)** -- The queue holds at most one level of the tree at a time, where w is the maximum width. For a complete binary tree, the widest level has roughly n/2 nodes, so worst-case space is O(n).

**When to use this approach**

- **Best when:** You want an iterative solution that avoids recursion, or when the problem also asks for level-order information. BFS is also easier to reason about for very deep trees since it avoids stack overflow.
- **Avoid when:** The tree is very wide but shallow, making the queue large. Also slightly more code than the recursive version, so it is not the fastest to write in an interview.

---

### Approach 3 -- Iterative DFS with Stack

**Intuition**

This is the iterative counterpart of the recursive DFS. Instead of the implicit call stack, we use an explicit stack. The traversal order is depth-first (preorder), and at each node we swap children and push them onto the stack. The logic is nearly identical to the BFS version -- just replace the queue with a stack (LIFO instead of FIFO).

**Algorithm**

1. If `root` is `None`, return `None`.
2. Initialize a stack with `root`.
3. While the stack is not empty:
   - Pop a node.
   - Swap its `left` and `right` children.
   - If the new `left` child exists, push it.
   - If the new `right` child exists, push it.
4. Return `root`.

**Code**

```python
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        stack = [root]  # explicit stack for iterative DFS

        while stack:
            node = stack.pop()  # process nodes in depth-first order

            # Swap children of the current node
            node.left, node.right = node.right, node.left

            # Push non-null children for processing
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)

        return root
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

Inverting a binary tree is the simplest example of a **structural tree transformation**: apply a local operation (swap children) at every node, and the global structure changes accordingly. The key insight is that every traversal order -- preorder, postorder, level-order -- works equally well, because swapping at each node is independent of the order you visit them. This problem teaches you that tree transformations decompose into "do something at each node" plus "visit every node," and the traversal strategy (recursive DFS, iterative BFS, iterative DFS) is a separate, interchangeable choice.

---

## Related Problems

- **[101. Symmetric Tree](https://leetcode.com/problems/symmetric-tree/)** -- Check whether a tree is a mirror of itself, the verification counterpart of this transformation.
- **[100. Same Tree](https://leetcode.com/problems/same-tree/)** -- Compare two trees node-by-node, another fundamental recursive tree problem.
- **[104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)** -- Simple recursive tree traversal that builds intuition for tree DFS.
- **[102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)** -- BFS on a tree, directly related to Approach 2.
- **[572. Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/)** -- Combines recursive traversal with structural comparison.
