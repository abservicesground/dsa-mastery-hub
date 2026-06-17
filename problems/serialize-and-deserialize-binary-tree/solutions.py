# ============================================================
# Problem: Serialize and Deserialize Binary Tree (LeetCode #297)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from typing import Optional
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- Approach 1: Preorder DFS ---
# Time: O(n) | Space: O(n)
class DFSCodec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        """Preorder traversal, using 'N' for null nodes."""
        tokens = []

        def dfs(node):
            if not node:
                tokens.append('N')
                return
            tokens.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ','.join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Reconstruct tree from preorder tokens."""
        tokens = iter(data.split(','))

        def build():
            val = next(tokens)
            if val == 'N':
                return None
            node = TreeNode(int(val))
            node.left = build()
            node.right = build()
            return node

        return build()


# --- Approach 2: BFS (Level-Order) ---
# Time: O(n) | Space: O(n)
class BFSCodec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        """Level-order traversal, 'N' for nulls."""
        if not root:
            return 'N'
        tokens = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node:
                tokens.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                tokens.append('N')
        return ','.join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Reconstruct tree from level-order tokens."""
        tokens = data.split(',')
        if tokens[0] == 'N':
            return None
        root = TreeNode(int(tokens[0]))
        queue = deque([root])
        index = 1
        while queue:
            node = queue.popleft()
            # Left child
            if tokens[index] != 'N':
                node.left = TreeNode(int(tokens[index]))
                queue.append(node.left)
            index += 1
            # Right child
            if tokens[index] != 'N':
                node.right = TreeNode(int(tokens[index]))
                queue.append(node.right)
            index += 1
        return root


# --- LeetCode Submission ---
class Codec:
    def serialize(self, root):
        tokens = []
        def dfs(node):
            if not node:
                tokens.append('N')
                return
            tokens.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return ','.join(tokens)

    def deserialize(self, data):
        tokens = iter(data.split(','))
        def build():
            val = next(tokens)
            if val == 'N':
                return None
            node = TreeNode(int(val))
            node.left = build()
            node.right = build()
            return node
        return build()
