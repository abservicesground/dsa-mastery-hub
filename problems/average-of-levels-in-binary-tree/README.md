# Average of Levels in Binary Tree (LeetCode #637)

## Problem Statement

Given the root of a binary tree, return the average value of the nodes on each level as an array.

**Constraints:**
- 1 ≤ number of nodes ≤ 10⁴
- -2³¹ ≤ Node.val ≤ 2³¹ - 1

## Examples

**Example 1:**
```
Input: root = [3,9,20,null,null,15,7]
Output: [3.0, 14.5, 11.0]
Level 0: 3/1 = 3.0
Level 1: (9+20)/2 = 14.5
Level 2: (15+7)/2 = 11.0
```

## Solutions

### Approach 1 — BFS (Level Order)

**Intuition**
Process level by level using a queue. At each level, compute the sum and count of nodes to get the average.

**Code**
```python
def averageOfLevels(self, root):
    from collections import deque
    result = []
    queue = deque([root])
    while queue:
        level_sum = 0
        level_size = len(queue)
        for _ in range(level_size):
            node = queue.popleft()
            level_sum += node.val
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level_sum / level_size)
    return result
```

**Complexity**
- Time: O(n). Space: O(w) where w is max width.

**When to use this approach**
- Best when: always — natural BFS level-by-level processing.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| BFS | O(n) | O(w) | Only approach needed |

## Key Takeaway

Level-order traversal (BFS) with level-size tracking is the standard pattern for any "per-level" tree operation. The inner loop `for _ in range(len(queue))` processes exactly one level at a time.

## Related Problems

- [Binary Tree Level Order Traversal](../binary-tree-level-order-traversal/) — #102
- [Maximum Depth of Binary Tree](../maximum-depth-of-binary-tree/) — #104
- [Rotting Oranges](../rotting-oranges/) — #994 — Multi-source BFS
