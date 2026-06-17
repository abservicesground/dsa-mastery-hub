# ============================================================
# Problem: Binary Tree Right Side View (LeetCode #199)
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
# Time: O(n) | Space: O(n)
class BFSSolution:
    def rightSideView(self, root: TreeNode) -> list[int]:
        if not root:
            return []
        result = []
        queue = deque([root])
        while queue:
            level_size = len(queue)
            for i in range(level_size):
                node = queue.popleft()
                if i == level_size - 1:
                    result.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return result


# --- Approach 2: DFS (Right-First) ---
# Time: O(n) | Space: O(h)
class DFSSolution:
    def rightSideView(self, root: TreeNode) -> list[int]:
        result = []
        def dfs(node, depth):
            if not node:
                return
            if depth == len(result):
                result.append(node.val)
            dfs(node.right, depth + 1)
            dfs(node.left, depth + 1)
        dfs(root, 0)
        return result


# --- LeetCode Submission ---
class Solution:
    def rightSideView(self, root: TreeNode) -> list[int]:
        if not root:
            return []
        result = []
        queue = deque([root])
        while queue:
            level_size = len(queue)
            for i in range(level_size):
                node = queue.popleft()
                if i == level_size - 1:
                    result.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return result
