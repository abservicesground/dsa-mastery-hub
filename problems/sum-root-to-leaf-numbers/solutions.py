# ============================================================
# Problem: Sum Root to Leaf Numbers (LeetCode #129)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def sumNumbers(self, root: TreeNode) -> int:
        def dfs(node, num):
            if not node: return 0
            num = num * 10 + node.val
            if not node.left and not node.right: return num
            return dfs(node.left, num) + dfs(node.right, num)
        return dfs(root, 0)
