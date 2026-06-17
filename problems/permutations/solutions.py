"""
46. Permutations
https://leetcode.com/problems/permutations/

Original baseline solution credit: Gregory Hogg (@gahogg)
https://github.com/gahogg/Leetcode-Solutions
"""

from typing import List


# ==============================================================================
# Approach 1: Backtracking with Containment Check
# ==============================================================================
# Build permutations by picking unused elements one at a time.
# Uses "x not in sol" to avoid reusing an element within a permutation.
# Time: O(n * n!), Space: O(n)
# ==============================================================================

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans, sol = [], []  # ans = all permutations, sol = current partial permutation

        def backtrack():
            # Base case: partial permutation is complete
            if len(sol) == n:
                ans.append(sol[:])  # append a copy, not a reference
                return

            # Try every number that hasn't been used yet
            for x in nums:
                if x not in sol:  # O(n) containment check; fine for n <= 6
                    sol.append(x)   # choose
                    backtrack()     # explore
                    sol.pop()       # un-choose (backtrack)

        backtrack()
        return ans


# ==============================================================================
# Approach 2: Backtracking with Swap
# ==============================================================================
# Rearrange nums in place using swaps to generate permutations.
# Positions [0, start) are fixed; positions [start, n) are available.
# Avoids the O(n) membership check by partitioning the array.
# Time: O(n * n!), Space: O(n)
# ==============================================================================

class SolutionSwap:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        n = len(nums)

        def backtrack(start: int):
            # Base case: all positions are fixed
            if start == n:
                ans.append(nums[:])  # snapshot the current arrangement
                return

            # Try placing each available element at position 'start'
            for i in range(start, n):
                nums[start], nums[i] = nums[i], nums[start]  # swap in
                backtrack(start + 1)                           # recurse with next position
                nums[start], nums[i] = nums[i], nums[start]  # swap back (backtrack)

        backtrack(0)
        return ans
