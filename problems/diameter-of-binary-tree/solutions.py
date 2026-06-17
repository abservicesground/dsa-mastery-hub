# Diameter of Binary Tree - LeetCode #543
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions

from typing import Optional
from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# Solution 1: DFS Tracking Global Maximum (Optimal)
#
# Strategy: Compute the height of every subtree via post-order DFS.
#           At each node the diameter *through* that node is
#           left_height + right_height.  Track the running maximum.
#
# Time:  O(n)  -- every node visited once
# Space: O(h)  -- recursion stack depth (h = height of tree)
# ---------------------------------------------------------------------------
class SolutionDFSGlobalMax:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Use a one-element list so the nested function can mutate it
        # (avoids the need for 'nonlocal' in Python 3).
        largest_diameter = [0]

        def height(node: Optional[TreeNode]) -> int:
            """Return the height of the subtree rooted at *node*.
            As a side effect, update largest_diameter[0]."""
            if node is None:
                return 0  # Base case: null node has height 0

            left_height = height(node.left)    # Height of left subtree
            right_height = height(node.right)   # Height of right subtree

            # The diameter passing through this node is the sum of
            # the left and right subtree heights (counted in edges).
            diameter_through_node = left_height + right_height

            # Update the global maximum if this path is the longest so far.
            largest_diameter[0] = max(largest_diameter[0], diameter_through_node)

            # Return this node's height to its parent.
            return 1 + max(left_height, right_height)

        height(root)
        return largest_diameter[0]


# ---------------------------------------------------------------------------
# Solution 2: BFS Level-by-Level Height Calculation
#
# Strategy: Traverse the tree level-by-level using BFS.  For each node,
#           compute the height of its left and right subtrees with a
#           separate helper.  The diameter candidate at that node is the
#           sum of the two heights.  Track the overall maximum.
#
# Time:  O(n^2) -- BFS visits n nodes; height() is O(n) per call
# Space: O(n)   -- the BFS queue can hold up to n/2 nodes
# ---------------------------------------------------------------------------
class SolutionBFSHeight:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        max_diameter = 0
        queue = deque([root])  # Standard BFS queue

        while queue:
            node = queue.popleft()

            # Compute height of left and right subtrees independently.
            left_h = self._height(node.left)
            right_h = self._height(node.right)

            # Diameter through this node is the sum of subtree heights.
            max_diameter = max(max_diameter, left_h + right_h)

            # Enqueue children for further exploration.
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return max_diameter

    def _height(self, node: Optional[TreeNode]) -> int:
        """Compute the height of the subtree rooted at *node*."""
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))


# ---------------------------------------------------------------------------
# Quick verification
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Build tree: [1, 2, 3, 4, 5]
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)

    sol1 = SolutionDFSGlobalMax()
    sol2 = SolutionBFSHeight()

    assert sol1.diameterOfBinaryTree(root) == 3, "DFS solution failed"
    assert sol2.diameterOfBinaryTree(root) == 3, "BFS solution failed"

    # Edge case: single node
    single = TreeNode(42)
    assert sol1.diameterOfBinaryTree(single) == 0
    assert sol2.diameterOfBinaryTree(single) == 0

    print("All tests passed.")
