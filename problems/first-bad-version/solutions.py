# ============================================================
# Problem: First Bad Version (LeetCode #278)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# The isBadVersion API is provided by LeetCode
def isBadVersion(version): pass  # Placeholder


# --- Approach 1: Binary Search ---
# Time: O(log n) | Space: O(1)
class BinarySearchSolution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left < right:
            mid = left + (right - left) // 2  # Avoid overflow
            if isBadVersion(mid):
                right = mid     # mid could be the answer
            else:
                left = mid + 1  # mid is good, search right
        return left


# --- LeetCode Submission ---
class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left
