# Same Tree

**LeetCode #100** | Easy | Tree, Depth-First Search, Breadth-First Search, Binary Tree

## Problem Statement

Given the roots of two binary trees `p` and `q`, write a function to check if they are the same or not. Two binary trees are considered the same if they are structurally identical and the nodes have the same values at every corresponding position.

**Constraints:**
- `0 <= number of nodes <= 100`
- `-10^4 <= Node.val <= 10^4`

---

## Examples

### Example 1

**Input:** `p = [1, 2, 3]`, `q = [1, 2, 3]`
**Output:** `true`

**Trace:**
```
    p:        q:
     1         1
    / \       / \
   2   3     2   3
```
- Compare roots: both are 1. Values match.
- Recurse left: both are 2 (leaves). Values match, no children to compare.
- Recurse right: both are 3 (leaves). Values match, no children to compare.
- All nodes match structurally and by value, so return `true`.

### Example 2

**Input:** `p = [1, 2]`, `q = [1, null, 2]`
**Output:** `false`

**Trace:**
```
    p:        q:
     1         1
    /           \
   2             2
```
- Compare roots: both are 1. Values match.
- Recurse left: p has node 2, q has `None`. One is null and the other is not.
- Structure differs, so return `false`.

### Example 3

**Input:** `p = [1, 2, 1]`, `q = [1, 1, 2]`
**Output:** `false`

**Trace:**
```
    p:        q:
     1         1
    / \       / \
   2   1     1   2
```
- Compare roots: both are 1. Values match.
- Recurse left: p has 2, q has 1. Values differ.
- Return `false` immediately without checking right subtrees.

---

## Solutions

### Approach 1 -- Recursive DFS

**Intuition**

Two trees are the same if their roots have equal values and their left subtrees are the same and their right subtrees are the same. This recursive definition maps directly to a recursive function. The base cases handle the situations where one or both nodes are `None`: if both are `None`, the (sub)trees match; if only one is `None`, the structures differ.

**Algorithm**

1. If both `p` and `q` are `None`, return `True` (two empty trees are the same).
2. If exactly one of `p` or `q` is `None`, return `False` (structural mismatch).
3. If `p.val != q.val`, return `False` (value mismatch at this node).
4. Recursively check that the left subtrees are the same AND the right subtrees are the same.
5. Return the combined result.

**Code**

```python
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Base case: both nodes are null, subtrees match
        if not p and not q:
            return True

        # One node is null and the other is not -- structural mismatch
        if not p or not q:
            return False

        # Values at current position differ
        if p.val != q.val:
            return False

        # Both children must match for the trees to be the same
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
```

**Complexity**

- **Time: O(n)** -- Every node is visited at most once, where n is the number of nodes in the smaller tree. In the worst case (identical trees), all n nodes are compared.
- **Space: O(h)** -- The recursion stack grows to the height of the tree. Worst case O(n) for a completely skewed tree, O(log n) for a balanced tree.

**When to use this approach**

- **Best when:** You want the simplest, most natural solution. This is the standard interview answer and directly mirrors the recursive definition of tree equality.
- **Avoid when:** The trees are extremely deep (millions of levels) and stack overflow is a concern. In practice, the constraint of at most 100 nodes makes this a non-issue.

---

### Approach 2 -- Iterative BFS with Queue

**Intuition**

Instead of recursion, we can compare the two trees level by level using a queue. We enqueue pairs of corresponding nodes from both trees. At each step, we dequeue a pair, check if both are null, if one is null, or if their values differ. If all checks pass, we enqueue the children as corresponding pairs. If we process the entire queue without finding a mismatch, the trees are identical.

**Algorithm**

1. Initialize a queue (using `collections.deque`) with the pair `(p, q)`.
2. While the queue is not empty:
   - Dequeue a pair of nodes `(node_p, node_q)`.
   - If both are `None`, continue to the next pair.
   - If exactly one is `None`, return `False`.
   - If their values differ, return `False`.
   - Enqueue `(node_p.left, node_q.left)` and `(node_p.right, node_q.right)`.
3. If the loop completes, return `True`.

**Code**

```python
from collections import deque

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        queue = deque([(p, q)])  # seed with the two root nodes as a pair

        while queue:
            node_p, node_q = queue.popleft()  # compare nodes level by level

            # Both null: this pair matches, move on
            if not node_p and not node_q:
                continue

            # One null and the other not: structural mismatch
            if not node_p or not node_q:
                return False

            # Values differ at this position
            if node_p.val != node_q.val:
                return False

            # Enqueue corresponding children for comparison
            queue.append((node_p.left, node_q.left))
            queue.append((node_p.right, node_q.right))

        return True
```

**Complexity**

- **Time: O(n)** -- Every pair of corresponding nodes is dequeued and compared exactly once.
- **Space: O(w)** -- The queue holds at most one level of node-pairs at a time, where w is the maximum width. For a complete binary tree, the widest level has roughly n/2 nodes, so worst-case space is O(n).

**When to use this approach**

- **Best when:** You want an iterative solution that avoids recursion, or when you need to detect mismatches in level order (e.g., reporting which level differs first). BFS also avoids stack overflow on very deep trees.
- **Avoid when:** The tree is balanced and recursion is straightforward -- the recursive version is simpler and has the same time complexity with better space for deep narrow trees.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Recursive DFS | O(n) | O(h) | Simplicity, interview default |
| Iterative BFS (Queue) | O(n) | O(w) | Avoiding recursion, level-order mismatch detection |

---

## Key Takeaway

Same Tree is the canonical **structural comparison** problem for binary trees. The key insight is the three-part base case: both null (match), one null (mismatch), values differ (mismatch). Once you handle those, the rest is just "recurse on children." This same three-part check becomes a building block in harder problems like Subtree of Another Tree and Symmetric Tree, where you compare sub-structures within or between trees. Mastering this pattern gives you a reusable template for any problem that asks "are these two tree structures equivalent?"

---

## Related Problems

- **[101. Symmetric Tree](https://leetcode.com/problems/symmetric-tree/)** -- Check whether a tree is a mirror of itself; uses the same comparison logic but cross-compares left-right and right-left.
- **[226. Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/)** -- Transform a tree by swapping children, the structural modification counterpart of this comparison problem.
- **[572. Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/)** -- Uses `isSameTree` as a subroutine to check every subtree for a match.
- **[104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)** -- Simple recursive tree traversal that builds the same DFS intuition.
- **[110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/)** -- Another structural property check that combines recursion with tree traversal.
