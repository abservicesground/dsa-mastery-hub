"""
Binary Tree Level Order Traversal -- LeetCode #102 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: iterative BFS and recursive DFS.
"""

from typing import Optional, List
from collections import deque


# Definition for a binary tree node (provided by LeetCode).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==============================================================================
# Approach 1: BFS with Queue (Standard Level-by-Level)
# ==============================================================================
# Time:  O(n) -- every node is enqueued and dequeued exactly once
# Space: O(n) -- queue holds at most one full level (~n/2 for a complete tree)

class BFSLevelOrderSolution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []  # empty tree has no levels to traverse

        result = []
        queue = deque([root])  # seed the BFS queue with the root node

        while queue:
            level_size = len(queue)  # snapshot: how many nodes at this depth
            current_level = []       # collect values for the current level

            for _ in range(level_size):
                node = queue.popleft()          # dequeue the next node in this level
                current_level.append(node.val)  # record its value

                # Enqueue children -- they belong to the next level
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(current_level)  # finished this level, add to result

        return result


# ==============================================================================
# Approach 2: DFS with Level Tracking (Recursive)
# ==============================================================================
# Time:  O(n) -- every node is visited exactly once during the DFS
# Space: O(h) -- recursion stack depth equals tree height (worst case O(n))

class DFSLevelOrderSolution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result = []

        def dfs_collect_levels(node: Optional[TreeNode], depth: int) -> None:
            if not node:
                return  # base case: null node, nothing to record

            # First time reaching this depth -- create a new sub-list
            if depth == len(result):
                result.append([])

            result[depth].append(node.val)  # add value to its depth's list

            # Recurse left before right to maintain left-to-right order
            dfs_collect_levels(node.left, depth + 1)
            dfs_collect_levels(node.right, depth + 1)

        dfs_collect_levels(root, 0)
        return result


# ==============================================================================
# LeetCode submission (uses the BFS approach -- the standard for this problem)
# ==============================================================================

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            level_size = len(queue)
            current_level = []

            for _ in range(level_size):
                node = queue.popleft()
                current_level.append(node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(current_level)

        return result
