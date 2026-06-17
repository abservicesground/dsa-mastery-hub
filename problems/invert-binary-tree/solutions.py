"""
Invert Binary Tree -- LeetCode #226 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from recursive to iterative.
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
# Time:  O(n) -- every node is visited exactly once
# Space: O(h) -- recursion stack depth equals the tree height (worst case O(n))

class RecursiveDFSSolution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None  # base case: empty subtree is already inverted

        # Swap the two children of the current node
        root.left, root.right = root.right, root.left

        # Recursively invert both subtrees
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root


# ==============================================================================
# Approach 2: Iterative BFS with Queue
# ==============================================================================
# Time:  O(n) -- every node is dequeued and processed once
# Space: O(w) -- queue holds at most one level; w is the max width (~n/2)

class IterativeBFSSolution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        queue = deque([root])  # seed the BFS queue with the root node

        while queue:
            node = queue.popleft()  # process nodes level by level

            # Swap children of the current node
            node.left, node.right = node.right, node.left

            # Enqueue non-null children so they get processed in later iterations
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return root


# ==============================================================================
# Approach 3: Iterative DFS with Stack
# ==============================================================================
# Time:  O(n) -- every node is popped and processed once
# Space: O(h) -- stack depth equals tree height (worst case O(n) for skewed tree)

class IterativeDFSSolution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        stack = [root]  # explicit stack replaces the implicit recursion stack

        while stack:
            node = stack.pop()  # depth-first: last-in, first-out

            # Swap children of the current node
            node.left, node.right = node.right, node.left

            # Push non-null children onto the stack for later processing
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)

        return root


# ==============================================================================
# LeetCode submission (uses the recursive DFS approach)
# ==============================================================================

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root
