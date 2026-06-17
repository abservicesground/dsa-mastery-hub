# ============================================================
# Problem: Path Sum (LeetCode #112)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- Approach 1: DFS (Recursive) ---
# Time: O(n) | Space: O(h)
class DFSSolution:
    def hasPathSum(self, root: TreeNode, targetSum: int) -> bool:
        if not root:
            return False
        # Leaf node: check if remaining sum equals node value
        if not root.left and not root.right:
            return targetSum == root.val
        remaining = targetSum - root.val
        return (self.hasPathSum(root.left, remaining) or
                self.hasPathSum(root.right, remaining))


# --- Approach 2: BFS (Iterative) ---
# Time: O(n) | Space: O(w)
class BFSSolution:
    def hasPathSum(self, root: TreeNode, targetSum: int) -> bool:
        if not root:
            return False
        queue = deque([(root, targetSum - root.val)])
        while queue:
            node, remaining = queue.popleft()
            if not node.left and not node.right and remaining == 0:
                return True
            if node.left:
                queue.append((node.left, remaining - node.left.val))
            if node.right:
                queue.append((node.right, remaining - node.right.val))
        return False


# --- LeetCode Submission ---
class Solution:
    def hasPathSum(self, root: TreeNode, targetSum: int) -> bool:
        if not root:
            return False
        if not root.left and not root.right:
            return targetSum == root.val
        remaining = targetSum - root.val
        return (self.hasPathSum(root.left, remaining) or
                self.hasPathSum(root.right, remaining))
