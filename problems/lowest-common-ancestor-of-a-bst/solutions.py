"""
Lowest Common Ancestor of a Binary Search Tree -- LeetCode #235 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches, progressing from recursive to iterative.
"""

from typing import Optional


# Definition for a binary tree node (provided by LeetCode).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==============================================================================
# Approach 1: Recursive
# ==============================================================================
# Time:  O(h) -- follows a single root-to-LCA path
# Space: O(h) -- recursion stack depth equals path length (worst case O(n))

class RecursiveSolution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val < root.val and q.val < root.val:
            # Both p and q are smaller -- LCA must be in the left subtree
            return self.lowestCommonAncestor(root.left, p, q)
        elif p.val > root.val and q.val > root.val:
            # Both p and q are larger -- LCA must be in the right subtree
            return self.lowestCommonAncestor(root.right, p, q)
        else:
            # p and q split across this node, or one equals it -- this is the LCA
            return root


# ==============================================================================
# Approach 2: Iterative
# ==============================================================================
# Time:  O(h) -- same single-path traversal as recursive
# Space: O(1) -- only a pointer variable, no recursion stack

class IterativeSolution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        current = root  # start at the root and walk downward

        while current:
            if p.val < current.val and q.val < current.val:
                # Both nodes are in the left subtree -- go left
                current = current.left
            elif p.val > current.val and q.val > current.val:
                # Both nodes are in the right subtree -- go right
                current = current.right
            else:
                # Split point found -- current node is the LCA
                return current


# ==============================================================================
# LeetCode submission (uses the iterative approach for optimal space)
# ==============================================================================

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        current = root
        while current:
            if p.val < current.val and q.val < current.val:
                current = current.left
            elif p.val > current.val and q.val > current.val:
                current = current.right
            else:
                return current
