# ============================================================
# Problem: Majority Element (LeetCode #169)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import Counter

# --- Approach 1: Boyer-Moore Voting ---
# Time: O(n) | Space: O(1)
class BoyerMooreSolution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = None
        count = 0
        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if num == candidate else -1
        return candidate


# --- Approach 2: Hash Map Counting ---
# Time: O(n) | Space: O(n)
class HashMapSolution:
    def majorityElement(self, nums: list[int]) -> int:
        counts = Counter(nums)
        return max(counts, key=counts.get)


# --- Approach 3: Sorting ---
# Time: O(n log n) | Space: O(1)
class SortSolution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        return nums[len(nums) // 2]  # Majority element must be at the middle


# --- LeetCode Submission ---
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate, count = None, 0
        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if num == candidate else -1
        return candidate
