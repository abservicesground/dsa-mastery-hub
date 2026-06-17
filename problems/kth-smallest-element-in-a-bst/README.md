# Kth Smallest Element in a BST

**LeetCode #230** | Medium | Tree, Depth-First Search, Binary Search Tree, Binary Tree

## Problem Statement

Given the `root` of a binary search tree and an integer `k`, return the `k`th smallest value (1-indexed) among all the node values in the tree. Because the tree is a BST, an inorder traversal visits nodes in ascending order, so the problem reduces to finding the `k`th node visited during an inorder walk.

**Constraints:**
- `1 <= k <= n <= 10^4` (k is always valid)
- `0 <= Node.val <= 10^4`

---

## Examples

### Example 1

**Input:** `root = [3, 1, 4, null, 2]`, `k = 1`
**Output:** `1`

**Trace:**
```
        3
       / \
      1    4
       \
        2
```
- Inorder traversal visits: 1 -> 2 -> 3 -> 4.
- k = 1, so return the 1st element: **1**.

### Example 2

**Input:** `root = [5, 3, 6, 2, 4, null, null, 1]`, `k = 3`
**Output:** `3`

**Trace:**
```
            5
           / \
          3    6
         / \
        2    4
       /
      1
```
- Inorder traversal visits: 1 -> 2 -> 3 -> 4 -> 5 -> 6.
- k = 3, so return the 3rd element: **3**.
- With early stopping, we never visit nodes 4, 5, or 6 -- once our counter reaches k we return immediately.

---

## Solutions

### Approach 1 -- Recursive Inorder with Counter

**Intuition**

An inorder traversal of a BST produces values in sorted (ascending) order. Instead of collecting all values into a list and indexing, we maintain a counter that decrements each time we visit a node. When the counter reaches zero, the current node holds the answer. This lets us stop early without traversing the entire tree.

**Algorithm**

1. Initialize a counter `self.k` with the input `k` and a result holder `self.result`.
2. Define a recursive helper `inorder(node)`:
   - If `node` is `None` or the result has already been found, return (base case / pruning).
   - Recurse on `node.left` (visit the left subtree first -- smaller values).
   - Decrement `self.k`. If `self.k == 0`, store `node.val` in `self.result` and return.
   - Recurse on `node.right` (visit the right subtree -- larger values).
3. Call `inorder(root)` and return `self.result`.

**Code**

```python
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.k = k
        self.result = 0

        def inorder(node):
            if not node or self.k == 0:
                return  # base case or already found the answer

            inorder(node.left)   # visit left subtree (smaller values)

            self.k -= 1          # count this node
            if self.k == 0:
                self.result = node.val
                return           # early stop -- no need to continue

            inorder(node.right)  # visit right subtree (larger values)

        inorder(root)
        return self.result
```

**Complexity**

- **Time: O(n)** -- In the worst case we may visit all n nodes (e.g., k = n). On average, we visit only k + height nodes due to early stopping.
- **Space: O(n)** -- The recursion stack can grow up to the height of the tree, which is O(n) in the worst case (skewed tree) or O(log n) for a balanced tree.

**When to use this approach**

- **Best when:** You want a clean, intuitive recursive solution that directly mirrors the "inorder = sorted order" insight. Easy to write and explain in interviews.
- **Avoid when:** The tree is extremely deep and you are concerned about call-stack overflow, or when `kthSmallest` is called repeatedly on the same tree with different k values (consider augmenting the BST with subtree sizes instead).

---

### Approach 2 -- Iterative Inorder with Stack

**Intuition**

We can simulate the recursive inorder traversal using an explicit stack. Push all left children onto the stack to reach the smallest element first, then pop nodes one at a time. Each pop gives the next value in sorted order. After k pops, we have our answer. The iterative approach avoids recursion depth issues and makes the "count down to k" logic straightforward.

**Algorithm**

1. Initialize an empty `stack` and set `current = root`.
2. Loop while `stack` is non-empty or `current` is not `None`:
   - Push `current` and all its left descendants onto the stack (go as far left as possible).
   - Pop the top node -- this is the next smallest unvisited value.
   - Decrement `k`. If `k == 0`, return the popped node's value.
   - Set `current = node.right` to process the right subtree next.
3. (The loop always exits via the `k == 0` return since k is guaranteed valid.)

**Code**

```python
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []
        current = root

        while stack or current:
            # Go as far left as possible, pushing nodes onto the stack
            while current:
                stack.append(current)
                current = current.left

            current = stack.pop()  # this node is the next in sorted order

            k -= 1
            if k == 0:
                return current.val  # found the kth smallest

            current = current.right  # move to the right subtree
```

**Complexity**

- **Time: O(n)** -- Worst case visits all n nodes (when k = n). On average, visits k + height nodes.
- **Space: O(n)** -- The stack holds at most h nodes (one root-to-leaf path), where h is the tree height. Worst case O(n) for a skewed tree, O(log n) for a balanced tree.

**When to use this approach**

- **Best when:** You want full control over the traversal without recursion, or when the interviewer asks for an iterative solution. The explicit stack also makes it easy to pause and resume traversal.
- **Avoid when:** Simplicity is the priority and the tree depth is manageable -- the recursive version is shorter and equally efficient.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Recursive Inorder with Counter | O(n) | O(n) | Clean recursive code, interview default |
| Iterative Inorder with Stack | O(n) | O(n) | Iterative control, avoiding stack overflow |

---

## Key Takeaway

The fundamental insight is that **an inorder traversal of a BST visits nodes in sorted (ascending) order**. This property converts the "kth smallest" problem into simply "perform inorder traversal and count to k." Both approaches exploit this -- the only difference is whether the traversal is managed by the call stack (recursive) or an explicit stack (iterative). Recognizing that inorder + BST = sorted order is one of the most important patterns in tree problems.

---

## Related Problems

- **[94. Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/)** -- The core traversal technique used in both approaches here.
- **[98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)** -- Another problem where the inorder-yields-sorted-order property is the key insight.
- **[173. Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/)** -- Essentially the iterative inorder stack approach wrapped in an iterator class.
- **[270. Closest Binary Search Tree Value](https://leetcode.com/problems/closest-binary-search-tree-value/)** -- Finding a specific value in a BST using its ordering property.
- **[285. Inorder Successor in BST](https://leetcode.com/problems/inorder-successor-in-bst/)** -- Finding the next node in inorder sequence, closely related to the iterative stack approach.
