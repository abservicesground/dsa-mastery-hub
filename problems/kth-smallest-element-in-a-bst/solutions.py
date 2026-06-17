"""
Kth Smallest Element in a BST -- LeetCode #230 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches, both leveraging the BST inorder = sorted order property.
"""

from typing import Optional


# Definition for a binary tree node (provided by LeetCode).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==============================================================================
# Approach 1: Recursive Inorder with Counter
# ==============================================================================
# Time:  O(n) -- visits at most all n nodes (early stops at k in the best case)
# Space: O(n) -- recursion stack depth equals tree height (O(n) worst, O(log n) balanced)

class RecursiveInorderSolution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.k = k          # counter that decrements as we visit nodes in order
        self.result = 0      # will hold the answer once k reaches 0

        def inorder(node):
            if not node or self.k == 0:
                return  # base case or already found the answer -- prune

            # Visit the left subtree first (smaller values in a BST)
            inorder(node.left)

            # Process the current node -- it is the next in sorted order
            self.k -= 1
            if self.k == 0:
                self.result = node.val
                return  # early stop -- no need to traverse further

            # Visit the right subtree (larger values in a BST)
            inorder(node.right)

        inorder(root)
        return self.result


# ==============================================================================
# Approach 2: Iterative Inorder with Stack
# ==============================================================================
# Time:  O(n) -- visits at most all n nodes (early stops at k in the best case)
# Space: O(n) -- stack holds at most h nodes (O(n) worst, O(log n) balanced)

class IterativeInorderSolution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []        # explicit stack to simulate recursive inorder traversal
        current = root    # pointer that walks down left edges

        while stack or current:
            # Go as far left as possible, pushing each node onto the stack
            while current:
                stack.append(current)
                current = current.left

            # Pop the top node -- it is the next smallest unvisited value
            current = stack.pop()

            # Count this visit; if we have visited k nodes, this is our answer
            k -= 1
            if k == 0:
                return current.val  # found the kth smallest element

            # Move to the right subtree to continue the inorder sequence
            current = current.right


# ==============================================================================
# LeetCode submission (uses the recursive inorder approach)
# ==============================================================================

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.k = k
        self.result = 0

        def inorder(node):
            if not node or self.k == 0:
                return
            inorder(node.left)
            self.k -= 1
            if self.k == 0:
                self.result = node.val
                return
            inorder(node.right)

        inorder(root)
        return self.result
