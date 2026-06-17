# ============================================================
# Problem: Populating Next Right Pointers in Each Node (LeetCode #116)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import deque

class Node:
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next

# --- Approach 1: BFS Level Order ---
# Time: O(n) | Space: O(n)
class BFSSolution:
    def connect(self, root: Node) -> Node:
        if not root:
            return root
        queue = deque([root])
        while queue:
            size = len(queue)
            for i in range(size):
                node = queue.popleft()
                node.next = queue[0] if i < size - 1 else None
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return root

# --- Approach 2: O(1) Space ---
# Time: O(n) | Space: O(1)
class ConstantSpaceSolution:
    def connect(self, root: Node) -> Node:
        leftmost = root
        while leftmost and leftmost.left:
            node = leftmost
            while node:
                node.left.next = node.right
                if node.next:
                    node.right.next = node.next.left
                node = node.next
            leftmost = leftmost.left
        return root


# --- LeetCode Submission ---
class Solution:
    def connect(self, root: 'Node') -> 'Node':
        leftmost = root
        while leftmost and leftmost.left:
            node = leftmost
            while node:
                node.left.next = node.right
                if node.next:
                    node.right.next = node.next.left
                node = node.next
            leftmost = leftmost.left
        return root
