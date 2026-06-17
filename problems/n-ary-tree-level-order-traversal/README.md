# N-ary Tree Level Order Traversal (LeetCode #429)

## Problem Statement

Given an n-ary tree, return the level order traversal of its nodes' values (i.e., from left to right, level by level).

**Constraints:**
- Height of tree ≤ 1000
- Total number of nodes ≤ 10⁴

## Examples

**Example 1:**
```
Input: root = [1,null,3,2,4,null,5,6]
Output: [[1],[3,2,4],[5,6]]
```

## Solutions

### Approach 1 — BFS (Queue)

**Intuition**
Standard level-order traversal. Process all nodes at the current level, enqueue their children for the next level.

**Code**
```python
def levelOrder(self, root):
    if not root: return []
    from collections import deque
    result = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            queue.extend(node.children)
        result.append(level)
    return result
```

**Complexity**
- Time: O(n). Space: O(n) for queue.

**When to use this approach**
- Best when: always — natural BFS approach for level-order.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| BFS | O(n) | O(n) | Only approach needed |

## Key Takeaway

N-ary level order traversal follows the exact same BFS template as binary trees, but enqueues all children instead of just left and right. The pattern of processing `len(queue)` nodes per iteration to separate levels is fundamental.

## Related Problems

- [Binary Tree Level Order Traversal](../binary-tree-level-order-traversal/) — #102
- [N-ary Tree Preorder Traversal](../n-ary-tree-preorder-traversal/) — #589
- [Average of Levels in Binary Tree](../average-of-levels-in-binary-tree/) — #637
