# Binary Tree Zigzag Level Order Traversal (LeetCode #103)

## Problem Statement

Return the zigzag level order traversal (alternating left-to-right and right-to-left).

## Solutions

### Approach 1 — BFS with Flag

**Code**
```python
def zigzagLevelOrder(self, root):
    if not root: return []
    from collections import deque
    result = []
    queue = deque([root])
    left_to_right = True
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level if left_to_right else level[::-1])
        left_to_right = not left_to_right
    return result
```

**Complexity:** Time O(n), Space O(n).

## Related Problems
- [Binary Tree Level Order Traversal](../binary-tree-level-order-traversal/) — #102
