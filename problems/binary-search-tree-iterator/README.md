# Binary Search Tree Iterator (LeetCode #173)

## Problem Statement

Implement an iterator over a BST's inorder traversal with next() and hasNext() in O(1) average time.

## Solutions

### Approach 1 — Controlled Stack

**Intuition:** Push all left children onto a stack. next() pops the top, then pushes all left children of its right child.

**Code**
```python
class BSTIterator:
    def __init__(self, root):
        self.stack = []
        self._push_left(root)

    def _push_left(self, node):
        while node:
            self.stack.append(node)
            node = node.left

    def next(self):
        node = self.stack.pop()
        self._push_left(node.right)
        return node.val

    def hasNext(self):
        return bool(self.stack)
```

**Complexity:** Time O(1) amortized, Space O(h).

## Related Problems
- [Kth Smallest Element in a BST](../kth-smallest-element-in-a-bst/) — #230
- [Validate Binary Search Tree](../validate-binary-search-tree/) — #98
