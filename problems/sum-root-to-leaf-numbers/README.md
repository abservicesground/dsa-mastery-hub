# Sum Root to Leaf Numbers (LeetCode #129)

## Problem Statement

Each root-to-leaf path represents a number (e.g., 1→2→3 = 123). Return the total sum of all root-to-leaf numbers.

## Solutions

### Approach 1 — DFS

**Code**
```python
def sumNumbers(self, root):
    def dfs(node, num):
        if not node: return 0
        num = num * 10 + node.val
        if not node.left and not node.right:
            return num
        return dfs(node.left, num) + dfs(node.right, num)
    return dfs(root, 0)
```

**Complexity:** Time O(n), Space O(h).

## Related Problems
- [Path Sum](../path-sum/) — #112
- [Binary Tree Maximum Path Sum](../binary-tree-maximum-path-sum/) — #124
