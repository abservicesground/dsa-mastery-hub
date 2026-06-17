# 98. Validate Binary Search Tree

**Difficulty:** Medium  
**Topics:** Tree, Depth-First Search, Binary Search Tree, Binary Tree  
**Credit:** Solution approach inspired by Gregory Hogg (@gahogg)

---

## Problem Statement

Given the `root` of a binary tree, determine if it is a valid binary search tree (BST).

A valid BST is defined as follows:
- The left subtree of a node contains only nodes with keys **strictly less than** the node's key.
- The right subtree of a node contains only nodes with keys **strictly greater than** the node's key.
- Both the left and right subtrees must also be binary search trees.

**Constraints:**
- The number of nodes in the tree is in the range `[1, 10^4]`.
- `-2^31 <= Node.val <= 2^31 - 1`

---

## Examples

### Example 1

```
Input:
        2
       / \
      1   3

Output: true
Explanation: The left child (1) is less than root (2), and the right child (3)
is greater than root (2). All BST properties hold.
```

### Example 2

```
Input:
        5
       / \
      1   4
         / \
        3   6

Output: false
Explanation: The root's right child is 4, which is less than 5. Additionally,
node 3 is in the right subtree of 5 but is less than 5, violating BST rules.
```

### Example 3

```
Input:
        5
       / \
      4   6
         / \
        3   7

Output: false
Explanation: Node 3 is in the right subtree of 5 but has value 3 < 5. Even
though 3 < 6 (its parent), it violates the constraint that ALL nodes in the
right subtree of 5 must be greater than 5.
```

---

## Solutions

### Solution 1: Recursive Validation with Min/Max Bounds

**Approach:** Pass down an allowed range `(low, high)` as you traverse the tree. At each node, verify that its value falls strictly within the current bounds. When going left, update the upper bound to the current node's value. When going right, update the lower bound. Start with bounds of `(-infinity, +infinity)`.

This is the baseline approach from Gregory Hogg.

- **Time Complexity:** O(n) where n = number of nodes (visit each node once)
- **Space Complexity:** O(h) where h = height of the tree (recursion stack)

### Solution 2: Inorder Traversal Checking Sorted Order

**Approach:** An inorder traversal of a valid BST produces values in strictly ascending order. Perform an inorder traversal and verify that each value is greater than the previous one. If any value is less than or equal to the previous, the tree is not a valid BST.

- **Time Complexity:** O(n) where n = number of nodes
- **Space Complexity:** O(h) for recursion stack, or O(n) if using an iterative stack

---

## Comparison Table

| Approach                       | Time  | Space | Pros                                         | Cons                                    |
|--------------------------------|-------|-------|----------------------------------------------|-----------------------------------------|
| Recursive with min/max bounds  | O(n)  | O(h)  | Clear constraint propagation, early exit     | Must handle integer overflow carefully  |
| Inorder traversal sorted check | O(n)  | O(h)  | Leverages fundamental BST property           | Cannot short-circuit as easily          |

---

## Key Takeaway

The most common mistake when validating a BST is only checking that each node is greater than its left child and less than its right child. This local check is insufficient -- for example, a node deep in the right subtree could be less than the root, violating the BST property. The correct approach is to **propagate constraints through the tree**: every node must satisfy bounds inherited from all of its ancestors, not just its immediate parent. This principle of carrying accumulated constraints through recursive calls applies broadly to many tree validation problems.

---

## Related Problems

- [94. Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) - Foundation for Solution 2
- [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) - Inorder traversal on BSTs
- [501. Find Mode in Binary Search Tree](https://leetcode.com/problems/find-mode-in-binary-search-tree/) - BST property exploitation
- [700. Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) - Basic BST operations
