# ============================================================
# Problem: Contains Duplicate II (LeetCode #219)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class SlidingWindowSolution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = set()
        for i, num in enumerate(nums):
            if num in seen:
                return True
            seen.add(num)
            if len(seen) > k:
                seen.remove(nums[i - k])
        return False

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = set()
        for i, num in enumerate(nums):
            if num in seen: return True
            seen.add(num)
            if len(seen) > k:
                seen.remove(nums[i - k])
        return False
