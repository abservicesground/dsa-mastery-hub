# ============================================================
# Problem: Construct Binary Tree from Inorder and Postorder (LeetCode #106)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# --- Approach 1: Recursive with Index Map ---
# Time: O(n) | Space: O(n)
class RecursiveSolution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode:
        idx_map = {v: i for i, v in enumerate(inorder)}
        self.post_idx = len(postorder) - 1

        def build(lo, hi):
            if lo > hi:
                return None
            root_val = postorder[self.post_idx]
            self.post_idx -= 1
            root = TreeNode(root_val)
            mid = idx_map[root_val]
            # Build right subtree first (postorder is left-right-root)
            root.right = build(mid + 1, hi)
            root.left = build(lo, mid - 1)
            return root

        return build(0, len(inorder) - 1)


# --- LeetCode Submission ---
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode:
        idx_map = {v: i for i, v in enumerate(inorder)}
        self.post_idx = len(postorder) - 1
        def build(lo, hi):
            if lo > hi: return None
            root_val = postorder[self.post_idx]
            self.post_idx -= 1
            root = TreeNode(root_val)
            mid = idx_map[root_val]
            root.right = build(mid + 1, hi)
            root.left = build(lo, mid - 1)
            return root
        return build(0, len(inorder) - 1)
