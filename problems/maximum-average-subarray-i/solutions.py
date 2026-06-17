# ============================================================
# Problem: Maximum Average Subarray I (LeetCode #643)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Fixed-Size Sliding Window ---
# Time: O(n) | Space: O(1)
class SlidingWindowSolution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window_sum = sum(nums[:k])
        max_sum = window_sum
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]  # Slide: add new, remove old
            max_sum = max(max_sum, window_sum)
        return max_sum / k


# --- LeetCode Submission ---
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window_sum = sum(nums[:k])
        max_sum = window_sum
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            max_sum = max(max_sum, window_sum)
        return max_sum / k
