"""
Maximum Depth of Binary Tree -- LeetCode #104 (Easy)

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
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0  # base case: empty subtree has depth 0

        # Recursively compute the depth of each subtree
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        # Current node adds 1 to the deeper subtree's depth
        return 1 + max(left_depth, right_depth)


# ==============================================================================
# Approach 2: Iterative BFS with Queue
# ==============================================================================
# Time:  O(n) -- every node is dequeued and processed once
# Space: O(w) -- queue holds at most one level; w is the max width (~n/2)

class IterativeBFSSolution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        queue = deque([root])  # seed the BFS queue with the root node
        depth = 0

        while queue:
            depth += 1  # entering a new level
            level_size = len(queue)  # number of nodes at this depth

            for _ in range(level_size):
                node = queue.popleft()  # process each node in the current level

                # Enqueue non-null children for the next level
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return depth


# ==============================================================================
# Approach 3: Iterative DFS with Stack
# ==============================================================================
# Time:  O(n) -- every node is popped and processed once
# Space: O(h) -- stack depth equals tree height (worst case O(n) for skewed tree)

class IterativeDFSSolution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        stack = [(root, 1)]  # each entry is (node, depth_of_that_node)
        max_depth = 0

        while stack:
            node, current_depth = stack.pop()  # depth-first: last-in, first-out

            # Track the deepest node seen so far
            max_depth = max(max_depth, current_depth)

            # Push non-null children with incremented depth
            if node.left:
                stack.append((node.left, current_depth + 1))
            if node.right:
                stack.append((node.right, current_depth + 1))

        return max_depth


# ==============================================================================
# LeetCode submission (uses the recursive DFS approach)
# ==============================================================================

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
