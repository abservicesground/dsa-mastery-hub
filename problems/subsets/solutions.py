# ============================================================
# Problem: Subsets (LeetCode #78)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Backtracking ---
# Time: O(n * 2^n) | Space: O(n) recursion depth
class BacktrackSolution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        def backtrack(start, current):
            result.append(current[:])
            for i in range(start, len(nums)):
                current.append(nums[i])
                backtrack(i + 1, current)
                current.pop()
        backtrack(0, [])
        return result


# --- Approach 2: Iterative (Cascading) ---
# Time: O(n * 2^n) | Space: O(n * 2^n)
class CascadingSolution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = [[]]
        for num in nums:
            result += [subset + [num] for subset in result]
        return result


# --- Approach 3: Bitmask ---
# Time: O(n * 2^n) | Space: O(n * 2^n)
class BitmaskSolution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        return [[nums[j] for j in range(n) if i & (1 << j)]
                for i in range(1 << n)]


# --- LeetCode Submission ---
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        def backtrack(start, current):
            result.append(current[:])
            for i in range(start, len(nums)):
                current.append(nums[i])
                backtrack(i + 1, current)
                current.pop()
        backtrack(0, [])
        return result
