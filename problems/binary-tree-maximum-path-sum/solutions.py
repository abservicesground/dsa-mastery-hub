# ============================================================
# Problem: Binary Tree Maximum Path Sum (LeetCode #124)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- Approach 1: DFS with Global Max ---
# Time: O(n) | Space: O(h) where h is tree height
class DFSSolution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max_sum = float('-inf')

        def max_gain(node: Optional[TreeNode]) -> int:
            """Return max gain if we extend a path through this node upward."""
            if not node:
                return 0

            # Max gain from left/right subtrees (clamp to 0 — don't take negative paths)
            left_gain = max(0, max_gain(node.left))
            right_gain = max(0, max_gain(node.right))

            # Path through this node as the "root" (highest point)
            path_through_node = node.val + left_gain + right_gain
            self.max_sum = max(self.max_sum, path_through_node)

            # Return max gain extending upward (can only go one direction)
            return node.val + max(left_gain, right_gain)

        max_gain(root)
        return self.max_sum


# --- Approach 2: DFS without Instance Variable ---
# Time: O(n) | Space: O(h)
class DFSNoInstanceVarSolution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        result = [float('-inf')]

        def dfs(node):
            if not node:
                return 0
            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))
            # Update global max considering path through this node
            result[0] = max(result[0], node.val + left + right)
            # Return single-direction max for parent
            return node.val + max(left, right)

        dfs(root)
        return result[0]


# --- LeetCode Submission ---
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max_sum = float('-inf')

        def max_gain(node):
            if not node:
                return 0
            left_gain = max(0, max_gain(node.left))
            right_gain = max(0, max_gain(node.right))
            self.max_sum = max(self.max_sum, node.val + left_gain + right_gain)
            return node.val + max(left_gain, right_gain)

        max_gain(root)
        return self.max_sum
