# ============================================================
# Problem: Average of Levels in Binary Tree (LeetCode #637)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- Approach 1: BFS (Level Order) ---
# Time: O(n) | Space: O(w)
class BFSSolution:
    def averageOfLevels(self, root: TreeNode) -> list[float]:
        result = []
        queue = deque([root])
        while queue:
            level_sum = 0
            level_size = len(queue)
            for _ in range(level_size):
                node = queue.popleft()
                level_sum += node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level_sum / level_size)
        return result


# --- LeetCode Submission ---
class Solution:
    def averageOfLevels(self, root: TreeNode) -> list[float]:
        result = []
        queue = deque([root])
        while queue:
            level_sum = 0
            level_size = len(queue)
            for _ in range(level_size):
                node = queue.popleft()
                level_sum += node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level_sum / level_size)
        return result
