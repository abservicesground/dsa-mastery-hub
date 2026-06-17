# ============================================================
# Problem: Flatten Binary Tree to Linked List (LeetCode #114)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# --- Approach 1: Iterative (Morris-like) ---
# Time: O(n) | Space: O(1)
class IterativeSolution:
    def flatten(self, root: TreeNode) -> None:
        curr = root
        while curr:
            if curr.left:
                # Find rightmost of left subtree
                rightmost = curr.left
                while rightmost.right:
                    rightmost = rightmost.right
                # Splice: left subtree → right
                rightmost.right = curr.right
                curr.right = curr.left
                curr.left = None
            curr = curr.right


# --- LeetCode Submission ---
class Solution:
    def flatten(self, root: TreeNode) -> None:
        curr = root
        while curr:
            if curr.left:
                rightmost = curr.left
                while rightmost.right:
                    rightmost = rightmost.right
                rightmost.right = curr.right
                curr.right = curr.left
                curr.left = None
            curr = curr.right
