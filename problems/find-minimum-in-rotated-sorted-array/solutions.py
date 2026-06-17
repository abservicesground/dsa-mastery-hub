# Problem: 153. Find Minimum in Rotated Sorted Array
# Baseline solutions by Gregory Hogg (@gahogg)
# Source: https://github.com/gahogg/Leetcode-Solutions
# Enhanced with additional approaches, comments, and analysis.


# ============================================================================
# Approach 1: Linear Scan
# Time: O(n) — visits every element once
# Space: O(1) — single tracking variable
# ============================================================================

class LinearScanSolution:
    def findMin(self, nums: list[int]) -> int:
        minimum = nums[0]  # start with the first element as our candidate
        for num in nums:
            minimum = min(minimum, num)  # update if we find something smaller
        return minimum


# ============================================================================
# Approach 2: Modified Binary Search (Optimal)
# Time: O(log n) — halves the search space each iteration
# Space: O(1) — only three integer variables
#
# Key idea: compare nums[mid] to nums[right] to determine which half
# contains the rotation point (and therefore the minimum).
#   - nums[mid] > nums[right] → rotation point is in [mid+1, right]
#   - nums[mid] < nums[right] → minimum is at mid or in [left, mid-1]
# ============================================================================

class BinarySearchSolution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2  # avoids potential overflow in other languages

            if nums[mid] > nums[right]:
                # the right half is unsorted — the rotation point (minimum)
                # must be somewhere in [mid+1, right]
                # mid itself cannot be the minimum because it exceeds nums[right]
                left = mid + 1
            else:
                # the right half is sorted — nums[mid] could be the minimum,
                # but there might be something smaller to the left of mid
                # so we keep mid in the search range by setting right = mid
                right = mid

        # when left == right, we have converged on the minimum
        return nums[left]


# ============================================================================
# LeetCode submission wrapper — uses the optimal binary search approach
# ============================================================================

class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]
