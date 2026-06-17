# Binary Tree Right Side View (LeetCode #199)

## Problem Statement

Given the root of a binary tree, return the values of the nodes you can see when looking at the tree from the right side (top to bottom).

**Constraints:**
- 0 ≤ number of nodes ≤ 100
- -100 ≤ Node.val ≤ 100

## Examples

**Example 1:**
```
Input: root = [1,2,3,null,5,null,4]
Output: [1,3,4]
Level 0: [1] → rightmost = 1
Level 1: [2,3] → rightmost = 3
Level 2: [5,4] → rightmost = 4
```

## Solutions

### Approach 1 — BFS (Level Order)

**Intuition**
Level-order traversal. The last node at each level is visible from the right side.

**Code**
```python
def rightSideView(self, root):
    if not root: return []
    from collections import deque
    result = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        for i in range(level_size):
            node = queue.popleft()
            if i == level_size - 1:
                result.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
    return result
```

**Complexity**
- Time: O(n). Space: O(n).

---

### Approach 2 — DFS (Right-First)

**Intuition**
DFS visiting right child first. Track the current depth; add value when visiting a depth for the first time.

**Code**
```python
def rightSideView(self, root):
    result = []
    def dfs(node, depth):
        if not node: return
        if depth == len(result):
            result.append(node.val)
        dfs(node.right, depth + 1)
        dfs(node.left, depth + 1)
    dfs(root, 0)
    return result
```

**Complexity**
- Time: O(n). Space: O(h).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| BFS | O(n) | O(n) | Clear level logic |
| DFS | O(n) | O(h) | Space-efficient |

## Key Takeaway

Right side view = last element per level. BFS captures this naturally. DFS works too if you visit right children first and only record the first node seen at each depth (which will be the rightmost).

## Related Problems

- [Binary Tree Level Order Traversal](../binary-tree-level-order-traversal/) — #102
- [Average of Levels in Binary Tree](../average-of-levels-in-binary-tree/) — #637
