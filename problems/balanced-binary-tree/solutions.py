# Balanced Binary Tree - LeetCode #110
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions

from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# Solution 1: Top-Down Recursive (Brute Force)
#
# Strategy: At each node, compute the heights of its left and right subtrees
#           using a helper.  Check the balance condition (|diff| <= 1), then
#           recurse into both children to verify the entire tree.
#
# Time:  O(n^2) -- height() is called for every node, each call is O(n)
# Space: O(n)   -- recursion stack in a skewed tree
# ---------------------------------------------------------------------------
class SolutionTopDown:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True  # An empty tree is balanced by definition.

        # Compute heights of left and right subtrees.
        left_height = self._height(root.left)
        right_height = self._height(root.right)

        # Check balance at this node AND recursively at both children.
        if abs(left_height - right_height) > 1:
            return False  # Current node violates the balance condition.

        # Both subtrees must themselves be balanced.
        return self.isBalanced(root.left) and self.isBalanced(root.right)

    def _height(self, node: Optional[TreeNode]) -> int:
        """Compute the height of the subtree rooted at *node*."""
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))


# ---------------------------------------------------------------------------
# Solution 2: Bottom-Up Recursive (Optimal)
#
# Strategy: Single post-order DFS that returns the height of each subtree.
#           If any subtree is unbalanced, return -1 as a sentinel value
#           that propagates upward, short-circuiting further computation.
#
# Time:  O(n)  -- every node visited exactly once
# Space: O(h)  -- recursion stack depth (h = height of tree)
# ---------------------------------------------------------------------------
class SolutionBottomUp:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self._check_height(root) != -1

    def _check_height(self, node: Optional[TreeNode]) -> int:
        """Return the height of the subtree, or -1 if it is unbalanced."""
        if node is None:
            return 0  # Base case: null node has height 0.

        # Recursively check and get the height of the left subtree.
        left_height = self._check_height(node.left)
        if left_height == -1:
            return -1  # Left subtree is unbalanced; propagate failure.

        # Recursively check and get the height of the right subtree.
        right_height = self._check_height(node.right)
        if right_height == -1:
            return -1  # Right subtree is unbalanced; propagate failure.

        # Check balance condition at the current node.
        if abs(left_height - right_height) > 1:
            return -1  # Current node violates balance; signal failure.

        # Node is balanced; return its height to the parent.
        return 1 + max(left_height, right_height)


# ---------------------------------------------------------------------------
# Quick verification
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Balanced tree: [3, 9, 20, null, null, 15, 7]
    #       3
    #      / \
    #     9  20
    #        / \
    #       15   7
    balanced = TreeNode(3)
    balanced.left = TreeNode(9)
    balanced.right = TreeNode(20)
    balanced.right.left = TreeNode(15)
    balanced.right.right = TreeNode(7)

    # Unbalanced tree: [1, 2, 2, 3, 3, null, null, 4, 4]
    #         1
    #        / \
    #       2   2
    #      / \
    #     3   3
    #    / \
    #   4   4
    unbalanced = TreeNode(1)
    unbalanced.left = TreeNode(2)
    unbalanced.right = TreeNode(2)
    unbalanced.left.left = TreeNode(3)
    unbalanced.left.right = TreeNode(3)
    unbalanced.left.left.left = TreeNode(4)
    unbalanced.left.left.right = TreeNode(4)

    sol1 = SolutionTopDown()
    sol2 = SolutionBottomUp()

    # Balanced tree tests
    assert sol1.isBalanced(balanced) is True, "Top-down failed on balanced tree"
    assert sol2.isBalanced(balanced) is True, "Bottom-up failed on balanced tree"

    # Unbalanced tree tests
    assert sol1.isBalanced(unbalanced) is False, "Top-down failed on unbalanced tree"
    assert sol2.isBalanced(unbalanced) is False, "Bottom-up failed on unbalanced tree"

    # Edge case: empty tree
    assert sol1.isBalanced(None) is True
    assert sol2.isBalanced(None) is True

    # Edge case: single node
    assert sol1.isBalanced(TreeNode(1)) is True
    assert sol2.isBalanced(TreeNode(1)) is True

    print("All tests passed.")
