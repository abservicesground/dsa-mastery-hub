# ============================================================
# Problem: Valid Perfect Square (LeetCode #367)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Binary Search ---
# Time: O(log n) | Space: O(1)
class BinarySearchSolution:
    def isPerfectSquare(self, num: int) -> bool:
        left, right = 1, num
        while left <= right:
            mid = (left + right) // 2
            square = mid * mid
            if square == num:
                return True
            elif square < num:
                left = mid + 1
            else:
                right = mid - 1
        return False


# --- Approach 2: Newton's Method ---
# Time: O(log log n) | Space: O(1)
class NewtonSolution:
    def isPerfectSquare(self, num: int) -> bool:
        guess = num
        # Newton's method converges quadratically to sqrt(num)
        while guess * guess > num:
            guess = (guess + num // guess) // 2
        return guess * guess == num


# --- LeetCode Submission ---
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        left, right = 1, num
        while left <= right:
            mid = (left + right) // 2
            square = mid * mid
            if square == num:
                return True
            elif square < num:
                left = mid + 1
            else:
                right = mid - 1
        return False
