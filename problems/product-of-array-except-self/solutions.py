"""
238. Product of Array Except Self

Baseline solutions by Gregory Hogg (@gahogg)
  https://github.com/gahogg/Leetcode-Solutions

Additional approaches, comments, and analysis added on top of that baseline.
"""

from typing import List


# ============================================================================
# Approach 1 — Brute Force  |  O(n^2) time, O(1) extra space
# ============================================================================

class BruteForceSolution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * n
        for i in range(n):
            prod = 1
            # Multiply every element except the one at index i
            for j in range(n):
                if i != j:
                    prod *= nums[j]
            ans[i] = prod
        return ans


# ============================================================================
# Approach 2 — Prefix & Suffix Arrays  |  O(n) time, O(n) extra space
# ============================================================================

class PrefixSuffixSolution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        # left_product[i] = product of nums[0] * nums[1] * ... * nums[i-1]
        left_product = [0] * n
        L = 1
        for i in range(n):
            left_product[i] = L
            L *= nums[i]

        # right_product[i] = product of nums[i+1] * nums[i+2] * ... * nums[n-1]
        right_product = [0] * n
        R = 1
        for i in range(n - 1, -1, -1):
            right_product[i] = R
            R *= nums[i]

        # Combine: answer[i] = left_product[i] * right_product[i]
        answer = [0] * n
        for i in range(n):
            answer[i] = left_product[i] * right_product[i]
        return answer


# ============================================================================
# Approach 3 — Optimized Single Array  |  O(n) time, O(1) extra space
# ============================================================================

class OptimizedSolution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [1] * n

        # Left pass: answer[i] accumulates the product of nums[0..i-1]
        L = 1
        for i in range(n):
            answer[i] = L
            L *= nums[i]

        # Right pass: multiply in the product of nums[i+1..n-1]
        R = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= R
            R *= nums[i]

        return answer


# Use the optimal solution as the default submission
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        return OptimizedSolution().productExceptSelf(nums)
