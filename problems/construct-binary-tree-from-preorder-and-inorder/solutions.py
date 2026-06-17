"""
Construct Binary Tree from Preorder and Inorder Traversal -- LeetCode #105 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: recursive with index slicing and
recursive with hash map for optimized lookup.
"""

from typing import Optional, List


# Definition for a binary tree node (provided by LeetCode).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==============================================================================
# Approach 1: Recursive with Index Slicing
# ==============================================================================
# Time:  O(n^2) -- index() is O(n) per call, array slicing copies each time
# Space: O(n^2) -- new sliced arrays created at every recursive level

class RecursiveSlicingSolution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Base case: no elements left to build a subtree
        if not preorder or not inorder:
            return None

        # The first element in preorder is always the root of this subtree
        root = TreeNode(preorder[0])

        # Find root's position in inorder to split left vs right subtree
        mid = inorder.index(preorder[0])  # O(n) linear scan

        # Elements before mid in inorder belong to the left subtree
        # Elements after mid in inorder belong to the right subtree
        # In preorder, the next 'mid' elements after the root are the left subtree
        root.left = self.buildTree(preorder[1:mid + 1], inorder[:mid])
        root.right = self.buildTree(preorder[mid + 1:], inorder[mid + 1:])

        return root


# ==============================================================================
# Approach 2: Recursive with Hash Map (Optimized Lookup)
# ==============================================================================
# Time:  O(n) -- each node created once, hash map gives O(1) root lookup
# Space: O(n) -- hash map stores n entries, recursion stack is O(h)

class RecursiveHashMapSolution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Pre-build a value -> index map for O(1) lookups in inorder
        inorder_map = {val: idx for idx, val in enumerate(inorder)}

        # Pointer into preorder -- advances globally across all recursive calls
        self.preorder_idx = 0

        def build(left: int, right: int) -> Optional[TreeNode]:
            """Build subtree from inorder[left..right]."""
            if left > right:
                return None  # empty range, no subtree to build

            # Current root is the next unprocessed element in preorder
            root_val = preorder[self.preorder_idx]
            self.preorder_idx += 1  # move to the next root for subsequent calls
            root = TreeNode(root_val)

            # Find where this root sits in inorder (O(1) via hash map)
            mid = inorder_map[root_val]

            # IMPORTANT: build left subtree FIRST because preorder visits
            # left children before right children
            root.left = build(left, mid - 1)    # all inorder elements left of root
            root.right = build(mid + 1, right)  # all inorder elements right of root

            return root

        return build(0, len(inorder) - 1)


# ==============================================================================
# LeetCode submission (uses the hash map approach for optimal performance)
# ==============================================================================

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_map = {val: idx for idx, val in enumerate(inorder)}
        self.preorder_idx = 0

        def build(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None

            root_val = preorder[self.preorder_idx]
            self.preorder_idx += 1
            root = TreeNode(root_val)

            mid = inorder_map[root_val]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)
