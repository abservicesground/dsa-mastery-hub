# Lowest Common Ancestor of a Binary Search Tree

**LeetCode #235** | Medium | Tree, Depth-First Search, Binary Search Tree, Binary Tree

## Problem Statement

Given a binary search tree (BST) and two nodes `p` and `q`, find their lowest common ancestor (LCA). The lowest common ancestor is the deepest node in the tree that has both `p` and `q` as descendants (a node is allowed to be a descendant of itself).

**Constraints:**
- `2 <= number of nodes <= 10^5`
- `-10^9 <= Node.val <= 10^9`
- All node values are unique.
- `p != q`
- Both `p` and `q` are guaranteed to exist in the tree.

---

## Examples

### Example 1

**Input:** `root = [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5]`, `p = 2`, `q = 8`
**Output:** `6`

**Trace:**
```
            6
           / \
          2   8
         / \ / \
        0  4 7  9
          / \
         3   5
```
- Start at root (6). Compare p=2 and q=8 against the current node value 6.
- p=2 < 6, but q=8 > 6 -- they are on opposite sides of the root.
- A split means the current node is the LCA. Return 6.

### Example 2

**Input:** `root = [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5]`, `p = 2`, `q = 4`
**Output:** `2`

**Trace:**
```
            6
           / \
          2   8
         / \ / \
        0  4 7  9
          / \
         3   5
```
- Start at root (6). Both p=2 and q=4 are less than 6 -- both lie in the left subtree.
- Move to node 2. Now p=2 equals the current node, and q=4 > 2.
- One of p or q matches the current node, so the current node is the LCA. Return 2.

### Example 3

**Input:** `root = [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5]`, `p = 3`, `q = 5`
**Output:** `4`

**Trace:**
```
            6
           / \
          2   8
         / \ / \
        0  4 7  9
          / \
         3   5
```
- Start at root (6). Both p=3 and q=5 are less than 6 -- go left.
- At node 2. Both p=3 and q=5 are greater than 2 -- go right.
- At node 4. p=3 < 4 and q=5 > 4 -- they split on opposite sides.
- The current node is the LCA. Return 4.

---

## Solutions

### Approach 1 -- Recursive

**Intuition**

In a BST, every node's left subtree contains only values smaller than the node, and its right subtree contains only values larger. This ordering lets us determine exactly which direction to search. If both `p` and `q` are smaller than the current node, the LCA must be in the left subtree. If both are larger, the LCA must be in the right subtree. The moment they fall on different sides -- or one of them equals the current node -- we have found the LCA. This is the baseline approach outlined by Gregory Hogg.

**Algorithm**

1. Start at `root`.
2. If both `p.val` and `q.val` are less than `root.val`, recurse into the left subtree.
3. If both `p.val` and `q.val` are greater than `root.val`, recurse into the right subtree.
4. Otherwise (values split, or one equals the current node), return `root` as the LCA.

**Code**

```python
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val < root.val and q.val < root.val:
            # Both nodes lie in the left subtree
            return self.lowestCommonAncestor(root.left, p, q)
        elif p.val > root.val and q.val > root.val:
            # Both nodes lie in the right subtree
            return self.lowestCommonAncestor(root.right, p, q)
        else:
            # Split point or match -- this node is the LCA
            return root
```

**Complexity**

- **Time: O(h)** -- We follow a single root-to-node path. In the worst case (skewed tree), h = n. For a balanced BST, h = log n.
- **Space: O(h)** -- Recursion stack depth equals the length of the path traversed. Worst case O(n) for a skewed tree, O(log n) for a balanced tree.

**When to use this approach**

- **Best when:** You want the clearest, most direct translation of the BST property into code. This is the natural first answer in an interview and the easiest to reason about.
- **Avoid when:** The tree could be extremely deep (millions of levels), where recursion stack overflow is a concern.

---

### Approach 2 -- Iterative

**Intuition**

The recursive solution follows a single path from root to the LCA without backtracking, so there is no branching to manage. This means we can trivially convert it to a `while` loop: just walk down the tree, going left or right based on the same comparisons, and stop as soon as the values split. This eliminates the recursion stack entirely, reducing space to O(1).

**Algorithm**

1. Set `current = root`.
2. While `current` is not `None`:
   - If both `p.val` and `q.val` are less than `current.val`, move `current` to `current.left`.
   - Else if both `p.val` and `q.val` are greater than `current.val`, move `current` to `current.right`.
   - Else, return `current` as the LCA (values split, or one matches).
3. The loop always terminates because `p` and `q` are guaranteed to exist.

**Code**

```python
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        current = root

        while current:
            if p.val < current.val and q.val < current.val:
                # Both nodes are smaller -- search the left subtree
                current = current.left
            elif p.val > current.val and q.val > current.val:
                # Both nodes are larger -- search the right subtree
                current = current.right
            else:
                # Values split or one matches -- found the LCA
                return current
```

**Complexity**

- **Time: O(h)** -- Same single-path traversal as the recursive version.
- **Space: O(1)** -- Only a single pointer variable is used; no recursion stack.

**When to use this approach**

- **Best when:** You want the most space-efficient solution, or the tree could be very deep. This is the strictly optimal version and demonstrates mastery of converting tail recursion to iteration.
- **Avoid when:** There is no real downside. This is the preferred production solution.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Recursive | O(h) | O(h) | Clarity, quick interview answer |
| Iterative | O(h) | O(1) | Optimal space, production code |

---

## Key Takeaway

The BST ordering property is the entire key to this problem. In a generic binary tree, finding the LCA requires visiting both subtrees and checking containment, leading to O(n) time. In a BST, comparing `p` and `q` against the current node value tells you exactly which direction to go, collapsing the search to a single root-to-node path in O(h) time. Whenever you see a tree problem on a BST, ask yourself: "Can I use the sorted structure to eliminate half the tree at each step?" -- the answer is almost always yes.

---

## Related Problems

- **[236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)** -- The general version without BST ordering, requiring O(n) traversal.
- **[700. Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/)** -- Same left/right decision logic, applied to finding a single node.
- **[98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)** -- Another problem that hinges on the BST ordering invariant.
- **[108. Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/)** -- Constructing a balanced BST, the inverse perspective of BST traversal.
- **[1644. Lowest Common Ancestor of a Binary Tree II](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree-ii/)** -- LCA when nodes might not exist in the tree.
