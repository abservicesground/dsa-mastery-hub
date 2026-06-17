# Count Nodes Equal to Average of Subtree (LeetCode #2265)

## Problem Statement

Given the root of a binary tree, return the number of nodes where the value equals the average of the values in its subtree. The average is the floor of the sum divided by the number of nodes.

**Constraints:**
- 1 ≤ number of nodes ≤ 1000
- 0 ≤ Node.val ≤ 1000

## Examples

**Example 1:**
```
Input: root = [4,8,5,0,1,null,6]
Output: 5
Node 4: subtree sum=24, count=6, avg=4 ✓
Node 8: subtree sum=9, count=3, avg=3 ✗
Node 5: subtree sum=11, count=2, avg=5 ✓
Node 0: sum=0, count=1, avg=0 ✓
Node 1: sum=1, count=1, avg=1 ✓
Node 6: sum=6, count=1, avg=6 ✓
```

## Solutions

### Approach 1 — DFS (Post-Order)

**Intuition**
Use post-order traversal to compute (sum, count) for each subtree bottom-up. At each node, check if node.val == sum // count.

**Code**
```python
def averageOfSubtree(self, root):
    result = 0
    def dfs(node):
        nonlocal result
        if not node: return (0, 0)
        left_sum, left_count = dfs(node.left)
        right_sum, right_count = dfs(node.right)
        total_sum = left_sum + right_sum + node.val
        total_count = left_count + right_count + 1
        if node.val == total_sum // total_count:
            result += 1
        return (total_sum, total_count)
    dfs(root)
    return result
```

**Complexity**
- Time: O(n). Space: O(h).

**When to use this approach**
- Best when: always — single-pass post-order is optimal.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Post-Order DFS | O(n) | O(h) | Only approach needed |

## Key Takeaway

Post-order traversal naturally aggregates subtree information bottom-up. Return (sum, count) tuples from children to compute the parent's subtree stats in O(1). This pattern applies to any "check property of every subtree" problem.

## Related Problems

- [Count Good Nodes in Binary Tree](../count-good-nodes-in-binary-tree/) — #1448
- [Maximum Depth of Binary Tree](../maximum-depth-of-binary-tree/) — #104
- [Balanced Binary Tree](../balanced-binary-tree/) — #110
- [Diameter of Binary Tree](../diameter-of-binary-tree/) — #543
