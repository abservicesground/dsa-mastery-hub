# Populating Next Right Pointers in Each Node (LeetCode #116)

## Problem Statement

Given a perfect binary tree, populate each node's `next` pointer to point to its next right node. If no next right node, set next to NULL.

**Constraints:**
- Number of nodes in [0, 2¹² - 1]
- Perfect binary tree

## Solutions

### Approach 1 — BFS Level Order

**Code**
```python
def connect(self, root):
    if not root: return root
    from collections import deque
    queue = deque([root])
    while queue:
        size = len(queue)
        for i in range(size):
            node = queue.popleft()
            node.next = queue[0] if i < size - 1 else None
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
    return root
```

### Approach 2 — O(1) Space Using next Pointers

**Intuition**
Use the already-established next pointers to traverse each level. For each node: connect left.next = right, and right.next = node.next.left (if node.next exists).

**Code**
```python
def connect(self, root):
    leftmost = root
    while leftmost and leftmost.left:
        node = leftmost
        while node:
            node.left.next = node.right
            if node.next:
                node.right.next = node.next.left
            node = node.next
        leftmost = leftmost.left
    return root
```

**Complexity**
- Time: O(n). Space: O(1).

## Key Takeaway

The O(1) space solution uses the next pointers from the current level to traverse and connect the next level — the already-built connections serve as the queue.

## Related Problems

- [Binary Tree Level Order Traversal](../binary-tree-level-order-traversal/) — #102
- [Binary Tree Right Side View](../right-view-of-binary-tree/) — #199
