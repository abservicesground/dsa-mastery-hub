# ============================================================
# Problem: Symmetric Tree (LeetCode #101)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import deque


# --- Approach 1: Recursive ---
# Time: O(n) | Space: O(h)
class RecursiveSolution:
    def isSymmetric(self, root) -> bool:
        def is_mirror(left, right):
            if not left and not right:
                return True
            if not left or not right:
                return False
            # Mirror check: left-left vs right-right, left-right vs right-left
            return (left.val == right.val
                    and is_mirror(left.left, right.right)
                    and is_mirror(left.right, right.left))
        return is_mirror(root.left, root.right)


# --- Approach 2: Iterative BFS ---
# Time: O(n) | Space: O(n)
class IterativeSolution:
    def isSymmetric(self, root) -> bool:
        queue = deque([(root.left, root.right)])
        while queue:
            left, right = queue.popleft()
            if not left and not right:
                continue
            if not left or not right or left.val != right.val:
                return False
            # Enqueue mirror pairs
            queue.append((left.left, right.right))
            queue.append((left.right, right.left))
        return True


# --- LeetCode Submission ---
class Solution:
    def isSymmetric(self, root) -> bool:
        def is_mirror(left, right):
            if not left and not right:
                return True
            if not left or not right:
                return False
            return (left.val == right.val
                    and is_mirror(left.left, right.right)
                    and is_mirror(left.right, right.left))
        return is_mirror(root.left, root.right)
