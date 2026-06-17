# Flatten Binary Tree to Linked List (LeetCode #114)

## Problem Statement

Given the root of a binary tree, flatten it into a "linked list" using the right pointers (in preorder).

## Solutions

### Approach 1 — Iterative (Morris-like)

**Intuition**
For each node with a left child: find the rightmost node of the left subtree, connect it to the current right child, move left subtree to right, set left to null.

**Code**
```python
def flatten(self, root):
    curr = root
    while curr:
        if curr.left:
            rightmost = curr.left
            while rightmost.right:
                rightmost = rightmost.right
            rightmost.right = curr.right
            curr.right = curr.left
            curr.left = None
        curr = curr.right
```

**Complexity**
- Time: O(n). Space: O(1).

## Key Takeaway

The iterative approach rewires pointers in-place without recursion. Finding the rightmost node of the left subtree and splicing it to the right child is the core operation.

## Related Problems

- [Binary Tree Level Order Traversal](../binary-tree-level-order-traversal/) — #102
- [Invert Binary Tree](../invert-binary-tree/) — #226
