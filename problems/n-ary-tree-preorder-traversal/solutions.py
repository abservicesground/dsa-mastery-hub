# ============================================================
# Problem: N-ary Tree Preorder Traversal (LeetCode #589)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children if children is not None else []


# --- Approach 1: Recursive DFS ---
# Time: O(n) | Space: O(h)
class RecursiveSolution:
    def preorder(self, root: Node) -> list[int]:
        result = []
        def dfs(node):
            if not node:
                return
            result.append(node.val)
            for child in node.children:
                dfs(child)
        dfs(root)
        return result


# --- Approach 2: Iterative (Stack) ---
# Time: O(n) | Space: O(n)
class IterativeSolution:
    def preorder(self, root: Node) -> list[int]:
        if not root:
            return []
        result = []
        stack = [root]
        while stack:
            node = stack.pop()
            result.append(node.val)
            # Push children in reverse so leftmost is processed first
            stack.extend(reversed(node.children))
        return result


# --- LeetCode Submission ---
class Solution:
    def preorder(self, root: 'Node') -> list[int]:
        result = []
        def dfs(node):
            if not node:
                return
            result.append(node.val)
            for child in node.children:
                dfs(child)
        dfs(root)
        return result
