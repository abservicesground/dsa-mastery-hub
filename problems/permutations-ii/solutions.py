# ============================================================
# Problem: Permutations II (LeetCode #47)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import Counter

# --- Approach 1: Backtracking with Counter ---
# Time: O(n! / product of kᵢ!) | Space: O(n)
class CounterBacktrackSolution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result = []
        counter = Counter(nums)

        def backtrack(path):
            if len(path) == len(nums):
                result.append(path[:])
                return
            for num in counter:
                if counter[num] > 0:
                    counter[num] -= 1
                    path.append(num)
                    backtrack(path)
                    path.pop()
                    counter[num] += 1

        backtrack([])
        return result


# --- LeetCode Submission ---
class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result = []
        counter = Counter(nums)
        def backtrack(path):
            if len(path) == len(nums):
                result.append(path[:])
                return
            for num in counter:
                if counter[num] > 0:
                    counter[num] -= 1
                    path.append(num)
                    backtrack(path)
                    path.pop()
                    counter[num] += 1
        backtrack([])
        return result
