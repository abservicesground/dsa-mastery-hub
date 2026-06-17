# Count Good Nodes in Binary Tree (LeetCode #1448)

## Problem Statement

Given a binary tree root, a node X is "good" if there are no nodes with a value greater than X on the path from root to X. Return the number of good nodes.

The root is always a good node.

**Constraints:**
- 1 ≤ number of nodes ≤ 10⁵
- -10⁴ ≤ Node.val ≤ 10⁴

## Examples

**Example 1:**
```
Input:      3
           / \
          1   4
         /   / \
        3   1   5

Output: 4
Good nodes: 3 (root), 3 (left→left, path max is 3), 4 (right, 4 ≥ 3), 5 (right→right, 5 ≥ 4)
Node 1 (left) is not good: 1 < 3
Node 1 (right→left) is not good: 1 < 4
```

## Solutions

### Approach 1 — DFS with Max Tracking

**Intuition**
As we traverse from root to each node, track the maximum value seen so far on the path. A node is "good" if its value ≥ the current path maximum. Pass the updated max down to children.

**Algorithm**
1. DFS from root with max_so_far = root.val.
2. At each node: if node.val ≥ max_so_far, it's good (count it).
3. Recurse on children with max_so_far = max(max_so_far, node.val).
4. Return total count.

**Code**
```python
def goodNodes(self, root):
    def dfs(node, max_so_far):
        if not node:
            return 0
        good = 1 if node.val >= max_so_far else 0
        max_so_far = max(max_so_far, node.val)
        return good + dfs(node.left, max_so_far) + dfs(node.right, max_so_far)
    return dfs(root, root.val)
```

**Complexity**
- Time: O(n) — visit every node once.
- Space: O(h) — recursion stack, where h is tree height.

**When to use this approach**
- Best when: always — clean, optimal, and easy to understand.

---

### Approach 2 — BFS with Max Tracking

**Intuition**
Level-order traversal, storing (node, max_along_path) pairs in the queue. Same logic, iterative.

**Code**
```python
def goodNodes(self, root):
    from collections import deque
    count = 0
    queue = deque([(root, root.val)])
    while queue:
        node, max_so_far = queue.popleft()
        if node.val >= max_so_far:
            count += 1
        new_max = max(max_so_far, node.val)
        if node.left: queue.append((node.left, new_max))
        if node.right: queue.append((node.right, new_max))
    return count
```

**Complexity**
- Time: O(n). Space: O(w) where w is max width of the tree.

**When to use this approach**
- Best when: iterative solution preferred, or tree is very deep (avoid stack overflow).
- Avoid when: DFS is simpler and sufficient.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| DFS | O(n) | O(h) | Clean recursive solution |
| BFS | O(n) | O(w) | Iterative, very deep trees |

## Key Takeaway

"Track some property along the root-to-node path" is a common tree pattern. Here it's the path maximum, but the same DFS-with-parameter technique works for path sums, path lengths, or any monotonic property. The key insight is passing state down through recursion rather than returning it up.

## Related Problems

- [Binary Tree Maximum Path Sum](../binary-tree-maximum-path-sum/) — #124
- [Path Sum](https://leetcode.com/problems/path-sum/) — #112
- [Maximum Depth of Binary Tree](../maximum-depth-of-binary-tree/) — #104
- [Validate Binary Search Tree](../validate-binary-search-tree/) — #98 — Track valid range along path
- [Diameter of Binary Tree](../diameter-of-binary-tree/) — #543
