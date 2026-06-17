# Minimum Absolute Difference in BST (LeetCode #530)

## Problem Statement

Given the root of a BST, return the minimum absolute difference between the values of any two different nodes in the tree.

**Constraints:**
- 2 ≤ number of nodes ≤ 10⁴
- 0 ≤ Node.val ≤ 10⁵

## Examples

**Example 1:**
```
Input: root = [4,2,6,1,3]
Output: 1
Minimum difference is between nodes 2 and 3 (or 3 and 4).
```

## Solutions

### Approach 1 — In-Order Traversal

**Intuition**
In a BST, in-order traversal yields values in sorted order. The minimum difference must be between consecutive elements in this sorted order. Track the previous value and compute the difference at each step.

**Code**
```python
def getMinimumDifference(self, root):
    self.prev = None
    self.min_diff = float('inf')
    def inorder(node):
        if not node: return
        inorder(node.left)
        if self.prev is not None:
            self.min_diff = min(self.min_diff, node.val - self.prev)
        self.prev = node.val
        inorder(node.right)
    inorder(root)
    return self.min_diff
```

**Complexity**
- Time: O(n). Space: O(h).

**When to use this approach**
- Best when: always — exploits BST's sorted property directly.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| In-Order Traversal | O(n) | O(h) | Only approach needed |

## Key Takeaway

BST in-order traversal produces sorted output — this is the fundamental BST property. Any "find min/max difference" or "find closest" problem on a BST should immediately suggest in-order traversal and comparing consecutive elements.

## Related Problems

- [Validate Binary Search Tree](../validate-binary-search-tree/) — #98 — In-order sorted property
- [Kth Smallest Element in a BST](../kth-smallest-element-in-a-bst/) — #230
- [Lowest Common Ancestor of a BST](../lowest-common-ancestor-of-a-bst/) — #235
