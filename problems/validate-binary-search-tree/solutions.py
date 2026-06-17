# 98. Validate Binary Search Tree
# Credit: Solution approach inspired by Gregory Hogg (@gahogg)
# https://leetcode.com/problems/validate-binary-search-tree/

from typing import Optional
import math


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ----------------------------------------------------------------------
# Solution 1: Recursive Validation with Min/Max Bounds
# Time: O(n)  |  Space: O(h)
#
# Pass an allowed range (low, high) down the tree. Each node must have
# a value strictly within these bounds. Update bounds as we recurse:
#   - Going left:  upper bound becomes current node's value
#   - Going right: lower bound becomes current node's value
#
# This is the baseline approach from Gregory Hogg.
# ----------------------------------------------------------------------
class SolutionRecursiveBounds:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self._validate(root, low=-math.inf, high=math.inf)

    def _validate(self, node: Optional[TreeNode], low: float, high: float) -> bool:
        """Check that node's value is within (low, high) and recurse."""
        # An empty subtree is always valid
        if not node:
            return True

        # The current node must be strictly within the allowed range
        if node.val <= low or node.val >= high:
            return False

        # Left subtree: all values must be less than current node
        # Right subtree: all values must be greater than current node
        left_valid = self._validate(node.left, low=low, high=node.val)
        right_valid = self._validate(node.right, low=node.val, high=high)

        return left_valid and right_valid


# ----------------------------------------------------------------------
# Solution 2: Inorder Traversal Checking Sorted Order
# Time: O(n)  |  Space: O(h)
#
# A valid BST's inorder traversal produces strictly ascending values.
# We track the previously visited value and ensure each new value is
# strictly greater than the last.
# ----------------------------------------------------------------------
class SolutionInorderTraversal:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # Track the value of the previously visited node
        self.previous_value = -math.inf
        return self._inorder_check(root)

    def _inorder_check(self, node: Optional[TreeNode]) -> bool:
        """Perform inorder traversal, verifying ascending order."""
        if not node:
            return True

        # Visit left subtree first (inorder: left -> root -> right)
        if not self._inorder_check(node.left):
            return False

        # Check current node against the previously visited value
        if node.val <= self.previous_value:
            return False  # Not strictly ascending -- invalid BST

        # Update previous value to current node
        self.previous_value = node.val

        # Visit right subtree
        return self._inorder_check(node.right)


# ----------------------------------------------------------------------
# Solution 2b: Iterative Inorder with Explicit Stack
# Time: O(n)  |  Space: O(h)
#
# Same logic as Solution 2 but uses an explicit stack instead of
# recursion. Useful for very deep trees to avoid stack overflow.
# ----------------------------------------------------------------------
class SolutionIterativeInorder:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        stack = []
        previous_value = -math.inf
        current = root

        while current or stack:
            # Push all left children onto the stack
            while current:
                stack.append(current)
                current = current.left

            # Process the top of the stack (leftmost unvisited node)
            current = stack.pop()

            # Each value must be strictly greater than the previous
            if current.val <= previous_value:
                return False

            previous_value = current.val

            # Move to the right subtree
            current = current.right

        return True


# ----------------------------------------------------------------------
# Helper: Build a tree from a level-order list (for local testing)
# ----------------------------------------------------------------------
def build_tree(values):
    """Build a binary tree from a level-order list. None represents missing nodes."""
    if not values:
        return None
    root = TreeNode(values[0])
    queue = [root]
    index = 1
    while queue and index < len(values):
        current = queue.pop(0)
        # Left child
        if index < len(values) and values[index] is not None:
            current.left = TreeNode(values[index])
            queue.append(current.left)
        index += 1
        # Right child
        if index < len(values) and values[index] is not None:
            current.right = TreeNode(values[index])
            queue.append(current.right)
        index += 1
    return root


# ----------------------------------------------------------------------
# Local verification
# ----------------------------------------------------------------------
if __name__ == "__main__":
    # Example 1: [2, 1, 3] -> True
    tree1 = build_tree([2, 1, 3])

    # Example 2: [5, 1, 4, None, None, 3, 6] -> False
    tree2 = build_tree([5, 1, 4, None, None, 3, 6])

    # Example 3: [5, 4, 6, None, None, 3, 7] -> False (3 violates BST in right subtree of 5)
    tree3 = build_tree([5, 4, 6, None, None, 3, 7])

    solvers = [
        ("Recursive Bounds", SolutionRecursiveBounds()),
        ("Inorder Traversal", SolutionInorderTraversal()),
        ("Iterative Inorder", SolutionIterativeInorder()),
    ]

    for name, solver in solvers:
        r1 = solver.isValidBST(tree1)
        r2 = solver.isValidBST(tree2)
        r3 = solver.isValidBST(tree3)
        print(f"{name}: Ex1={r1} (exp True), Ex2={r2} (exp False), Ex3={r3} (exp False)")
