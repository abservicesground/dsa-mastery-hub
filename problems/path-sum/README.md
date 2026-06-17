# Path Sum (LeetCode #112)

## Problem Statement

Given the root of a binary tree and an integer `targetSum`, return true if the tree has a root-to-leaf path such that adding up all the values along the path equals targetSum. A leaf is a node with no children.

**Constraints:**
- 0 ≤ number of nodes ≤ 5000
- -1000 ≤ Node.val ≤ 1000
- -1000 ≤ targetSum ≤ 1000

## Examples

**Example 1:**
```
Input: root = [5,4,8,11,null,13,4,7,2,null,null,null,1], targetSum = 22
Output: true
Path: 5 → 4 → 11 → 2 = 22
```

**Example 2:**
```
Input: root = [1,2,3], targetSum = 5
Output: false
```

## Solutions

### Approach 1 — DFS (Recursive)

**Intuition**
Subtract the current node's value from targetSum as we go. At a leaf, check if the remaining sum is 0.

**Code**
```python
def hasPathSum(self, root, targetSum):
    if not root: return False
    if not root.left and not root.right:
        return targetSum == root.val
    remaining = targetSum - root.val
    return self.hasPathSum(root.left, remaining) or self.hasPathSum(root.right, remaining)
```

**Complexity**
- Time: O(n). Space: O(h) — recursion stack.

**When to use this approach**
- Best when: clean, natural recursive solution.

---

### Approach 2 — BFS (Iterative)

**Intuition**
Use a queue of (node, remaining_sum) pairs. Process level by level.

**Code**
```python
def hasPathSum(self, root, targetSum):
    if not root: return False
    from collections import deque
    queue = deque([(root, targetSum - root.val)])
    while queue:
        node, remaining = queue.popleft()
        if not node.left and not node.right and remaining == 0:
            return True
        if node.left: queue.append((node.left, remaining - node.left.val))
        if node.right: queue.append((node.right, remaining - node.right.val))
    return False
```

**Complexity**
- Time: O(n). Space: O(w) — max width of tree.

**When to use this approach**
- Best when: iterative preferred, or need to find the shallowest path with target sum.
- Avoid when: DFS is simpler.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| DFS | O(n) | O(h) | Clean recursive solution |
| BFS | O(n) | O(w) | Iterative, shallowest path |

## Key Takeaway

Path Sum is the simplest root-to-leaf path problem. The key pattern: subtract the current value and pass the remainder down. This extends to Path Sum II (return all paths), Path Sum III (any start/end), and Binary Tree Maximum Path Sum (hardest variant).

## Related Problems

- [Binary Tree Maximum Path Sum](../binary-tree-maximum-path-sum/) — #124
- [Sum Root to Leaf Numbers](https://leetcode.com/problems/sum-root-to-leaf-numbers/) — #129
- [Path Sum II](https://leetcode.com/problems/path-sum-ii/) — #113 — Return all paths
- [Path Sum III](https://leetcode.com/problems/path-sum-iii/) — #437 — Any start/end
