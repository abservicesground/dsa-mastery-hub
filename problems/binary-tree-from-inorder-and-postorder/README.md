# Construct Binary Tree from Inorder and Postorder Traversal (LeetCode #106)

## Problem Statement

Given inorder and postorder traversal arrays, construct the binary tree.

**Constraints:**
- 1 ≤ inorder.length ≤ 3000
- All values are unique

## Solutions

### Approach 1 — Recursive with Index Map

**Intuition**
The last element of postorder is the root. Find it in inorder to split left/right subtrees. Use a hash map for O(1) inorder lookups.

**Code**
```python
def buildTree(self, inorder, postorder):
    idx_map = {v: i for i, v in enumerate(inorder)}
    self.post_idx = len(postorder) - 1
    def build(lo, hi):
        if lo > hi: return None
        root_val = postorder[self.post_idx]
        self.post_idx -= 1
        root = TreeNode(root_val)
        mid = idx_map[root_val]
        root.right = build(mid + 1, hi)  # Right first!
        root.left = build(lo, mid - 1)
        return root
    return build(0, len(inorder) - 1)
```

**Complexity**
- Time: O(n). Space: O(n).

## Key Takeaway

Similar to preorder+inorder construction, but process postorder from right to left and build right subtree before left.

## Related Problems

- [Construct Binary Tree from Preorder and Inorder](../construct-binary-tree-from-preorder-and-inorder/) — #105
- [Validate Binary Search Tree](../validate-binary-search-tree/) — #98
