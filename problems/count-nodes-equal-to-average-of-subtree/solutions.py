# ============================================================
# Problem: Count Nodes Equal to Average of Subtree (LeetCode #2265)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- Approach 1: Post-Order DFS ---
# Time: O(n) | Space: O(h)
class PostOrderSolution:
    def averageOfSubtree(self, root: TreeNode) -> int:
        self.result = 0

        def dfs(node):
            if not node:
                return (0, 0)  # (sum, count)

            left_sum, left_count = dfs(node.left)
            right_sum, right_count = dfs(node.right)

            total_sum = left_sum + right_sum + node.val
            total_count = left_count + right_count + 1

            if node.val == total_sum // total_count:
                self.result += 1

            return (total_sum, total_count)

        dfs(root)
        return self.result


# --- LeetCode Submission ---
class Solution:
    def averageOfSubtree(self, root: TreeNode) -> int:
        self.result = 0
        def dfs(node):
            if not node:
                return (0, 0)
            left_sum, left_count = dfs(node.left)
            right_sum, right_count = dfs(node.right)
            total_sum = left_sum + right_sum + node.val
            total_count = left_count + right_count + 1
            if node.val == total_sum // total_count:
                self.result += 1
            return (total_sum, total_count)
        dfs(root)
        return self.result
