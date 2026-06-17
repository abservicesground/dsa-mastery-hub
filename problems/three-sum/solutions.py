"""
15. 3Sum
https://leetcode.com/problems/3sum/

Original baseline solutions by Gregory Hogg (@gahogg).
Extended with brute force approach and detailed comments.
"""

from typing import List


# =============================================================================
# Approach 1: Brute Force
# Time: O(n^3) | Space: O(n)
# =============================================================================

class BruteForceSolution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        result = set()

        # Check every combination of three distinct indices
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    if nums[i] + nums[j] + nums[k] == 0:
                        # Sort the triplet to ensure duplicates are caught by the set
                        result.add(tuple(sorted([nums[i], nums[j], nums[k]])))

        return [list(t) for t in result]


# =============================================================================
# Approach 2: Hash Map
# Time: O(n^2) | Space: O(n)
# =============================================================================

class HashMapSolution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        h = {}           # value -> last seen index
        n = len(nums)
        s = set()        # stores sorted triplets as tuples for deduplication

        # Build the hash map: each value maps to its latest index
        for i, num in enumerate(nums):
            h[num] = i

        # For every pair (i, j), look up the complement in the map
        for i in range(n):
            for j in range(i + 1, n):
                desired = -nums[i] - nums[j]  # the value needed to reach sum zero

                # Ensure the found index is distinct from both i and j
                if desired in h and h[desired] != i and h[desired] != j:
                    s.add(tuple(sorted([nums[i], nums[j], desired])))

        return [list(t) for t in s]


# =============================================================================
# Approach 3: Sort + Two Pointers (Optimal)
# Time: O(n^2) | Space: O(n)
# =============================================================================

class TwoPointerSolution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()         # sorting enables two-pointer technique and duplicate skipping
        n = len(nums)
        answer = []

        for i in range(n):
            # Optimization: no three positive numbers can sum to zero
            if nums[i] > 0:
                break

            # Skip duplicate values for the first element
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            lo, hi = i + 1, n - 1  # two pointers converging inward

            while lo < hi:
                summ = nums[i] + nums[lo] + nums[hi]

                if summ == 0:
                    answer.append([nums[i], nums[lo], nums[hi]])
                    lo, hi = lo + 1, hi - 1

                    # Skip duplicate values for the second element
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1

                    # Skip duplicate values for the third element
                    while lo < hi and nums[hi] == nums[hi + 1]:
                        hi -= 1

                elif summ < 0:
                    lo += 1   # need a larger sum, move left pointer right
                else:
                    hi -= 1   # need a smaller sum, move right pointer left

        return answer
