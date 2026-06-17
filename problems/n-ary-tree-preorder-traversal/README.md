# N-ary Tree Preorder Traversal (LeetCode #589)

## Problem Statement

Given the root of an n-ary tree, return the preorder traversal of its nodes' values.

**Constraints:**
- 0 ≤ number of nodes ≤ 10⁴
- 0 ≤ Node.val ≤ 10⁴
- Height ≤ 1000

## Examples

**Example 1:**
```
Input: root = [1,null,3,2,4,null,5,6]
Output: [1,3,5,6,2,4]
```

## Solutions

### Approach 1 — Recursive DFS

**Intuition**
Visit the root, then recursively visit each child in order. Same as binary tree preorder but with N children.

**Code**
```python
def preorder(self, root):
    result = []
    def dfs(node):
        if not node: return
        result.append(node.val)
        for child in node.children:
            dfs(child)
    dfs(root)
    return result
```

**Complexity**
- Time: O(n). Space: O(h) recursion stack.

**When to use this approach**
- Best when: clean recursive solution.

---

### Approach 2 — Iterative (Stack)

**Intuition**
Use a stack. Push root, then for each popped node, add its value and push children in reverse order (so leftmost child is processed first).

**Code**
```python
def preorder(self, root):
    if not root: return []
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        stack.extend(reversed(node.children))
    return result
```

**Complexity**
- Time: O(n). Space: O(n) for stack.

**When to use this approach**
- Best when: iterative preferred, avoids recursion depth issues.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Recursive | O(n) | O(h) | Clean, simple |
| Iterative | O(n) | O(n) | No recursion stack |

## Key Takeaway

N-ary tree traversal is a direct generalization of binary tree traversal — replace "left, right" with "for child in children." The iterative version requires pushing children in reverse order to maintain left-to-right processing.

## Related Problems

- [Binary Tree Level Order Traversal](../binary-tree-level-order-traversal/) — #102
- [Maximum Depth of Binary Tree](../maximum-depth-of-binary-tree/) — #104
- [Invert Binary Tree](../invert-binary-tree/) — #226
