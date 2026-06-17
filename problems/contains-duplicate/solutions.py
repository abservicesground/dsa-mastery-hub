# Problem: 217. Contains Duplicate
# Baseline solutions by Gregory Hogg (@gahogg)
# Source: https://github.com/gahogg/Leetcode-Solutions
# Enhanced with additional approaches, comments, and analysis.


# ============================================================================
# Approach 1: Brute Force (Nested Loops)
# Time: O(n^2) — every pair is compared
# Space: O(1) — no extra data structures
# ============================================================================

class BruteForceSolution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):  # only check pairs where j > i to avoid redundant comparisons
                if nums[i] == nums[j]:
                    return True  # found a matching pair — duplicate exists
        return False  # exhausted all pairs with no match


# ============================================================================
# Approach 2: Sorting
# Time: O(n log n) — dominated by the sort; linear scan afterward is O(n)
# Space: O(1) auxiliary — in-place sort (Timsort uses O(n) internally for merges)
# ============================================================================

class SortingSolution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        nums.sort()  # after sorting, duplicates are adjacent
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:  # compare each element with its predecessor
                return True
        return False  # no adjacent duplicates found


# ============================================================================
# Approach 3: Hash Set (Optimal)
# Time: O(n) — single pass, O(1) amortized per set operation
# Space: O(n) — set stores up to n elements if all are unique
# ============================================================================

class HashSetSolution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:  # O(1) average lookup in hash set
                return True  # this value was already encountered
            seen.add(num)  # record this value as seen
        return False  # every element was unique


# ============================================================================
# LeetCode submission wrapper — uses the optimal hash set approach
# ============================================================================

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
