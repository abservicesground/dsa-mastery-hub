"""
Same Tree -- LeetCode #100 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: recursive DFS and iterative BFS.
"""

from typing import Optional
from collections import deque


# Definition for a binary tree node (provided by LeetCode).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==============================================================================
# Approach 1: Recursive DFS
# ==============================================================================
# Time:  O(n) -- every node is visited at most once
# Space: O(h) -- recursion stack depth equals the tree height (worst case O(n))

class RecursiveDFSSolution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Base case: both nodes are null, so both subtrees are empty and match
        if not p and not q:
            return True

        # One node is null and the other is not -- structural mismatch
        if not p or not q:
            return False

        # Values at this corresponding position differ
        if p.val != q.val:
            return False

        # Both children must match for the trees to be the same
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


# ==============================================================================
# Approach 2: Iterative BFS with Queue
# ==============================================================================
# Time:  O(n) -- every pair of corresponding nodes is compared once
# Space: O(w) -- queue holds at most one level of pairs; w is the max width

class IterativeBFSSolution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        queue = deque([(p, q)])  # seed the queue with both roots as a pair

        while queue:
            node_p, node_q = queue.popleft()  # compare pairs level by level

            # Both null: this pair of subtrees matches, skip to next pair
            if not node_p and not node_q:
                continue

            # One null and the other not: structural mismatch
            if not node_p or not node_q:
                return False

            # Values at this corresponding position differ
            if node_p.val != node_q.val:
                return False

            # Enqueue left children together and right children together
            queue.append((node_p.left, node_q.left))
            queue.append((node_p.right, node_q.right))

        # All pairs matched without any mismatch found
        return True


# ==============================================================================
# LeetCode submission (uses the recursive DFS approach)
# ==============================================================================

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
