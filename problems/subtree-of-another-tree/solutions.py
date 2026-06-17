# 572. Subtree of Another Tree
# Credit: Solution approach inspired by Gregory Hogg (@gahogg)
# https://leetcode.com/problems/subtree-of-another-tree/

from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ----------------------------------------------------------------------
# Solution 1: Recursive Check at Every Node
# Time: O(m * n)  |  Space: O(n)
#
# For each node in root, check if the subtree rooted there is identical
# to subRoot. This is the baseline approach from Gregory Hogg.
# ----------------------------------------------------------------------
class SolutionRecursive:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # Base cases: if subRoot is None, it is always a subtree
        if not subRoot:
            return True
        # If root is None but subRoot is not, no match possible
        if not root:
            return False

        # Check if the current root matches subRoot entirely
        if self._is_same_tree(root, subRoot):
            return True

        # Otherwise, recurse into left and right children of root
        return (self.isSubtree(root.left, subRoot) or
                self.isSubtree(root.right, subRoot))

    def _is_same_tree(self, tree_one: Optional[TreeNode], tree_two: Optional[TreeNode]) -> bool:
        """Check if two trees are structurally identical with the same values."""
        # Both None means matching empty subtrees
        if not tree_one and not tree_two:
            return True
        # One is None and the other is not -- mismatch
        if not tree_one or not tree_two:
            return False
        # Values must match, and both subtrees must match recursively
        return (tree_one.val == tree_two.val and
                self._is_same_tree(tree_one.left, tree_two.left) and
                self._is_same_tree(tree_one.right, tree_two.right))


# ----------------------------------------------------------------------
# Solution 2: String Serialization with Substring Matching
# Time: O(m + n)  |  Space: O(m + n)
#
# Serialize both trees into strings using preorder traversal with
# sentinel markers for null nodes. Then check if serialized subRoot
# is a substring of serialized root.
# ----------------------------------------------------------------------
class SolutionSerialization:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # Serialize both trees and check for substring containment
        root_serialized = self._serialize(root)
        subroot_serialized = self._serialize(subRoot)

        # Python 'in' operator uses an efficient substring search
        return subroot_serialized in root_serialized

    def _serialize(self, node: Optional[TreeNode]) -> str:
        """
        Serialize a tree using preorder traversal.

        Each node value is prefixed with a comma delimiter, and null
        nodes are represented as ',#'. The leading comma ensures that
        node values like '2' and '12' are not confused (they become
        ',2' and ',12').
        """
        if not node:
            return ",#"  # Sentinel for null node

        # Preorder: current node, then left subtree, then right subtree
        return ("," + str(node.val) +
                self._serialize(node.left) +
                self._serialize(node.right))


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
    # Example 1: root = [3,4,5,1,2], subRoot = [4,1,2] -> True
    root1 = build_tree([3, 4, 5, 1, 2])
    sub1 = build_tree([4, 1, 2])

    # Example 2: root = [3,4,5,1,2,None,None,None,None,0], subRoot = [4,1,2] -> False
    root2 = build_tree([3, 4, 5, 1, 2, None, None, None, None, 0])
    sub2 = build_tree([4, 1, 2])

    for name, solver in [("Recursive", SolutionRecursive()), ("Serialization", SolutionSerialization())]:
        result1 = solver.isSubtree(root1, sub1)
        result2 = solver.isSubtree(root2, sub2)
        print(f"{name}: Example 1 = {result1} (expected True), Example 2 = {result2} (expected False)")
