"""
Jump Game — LeetCode #55 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from brute force recursion
to optimal greedy.
"""


# ==============================================================================
# Approach 1: Brute Force Recursion
# ==============================================================================
# Time:  O(max^n) — each position branches up to max(nums) times, n levels deep
# Space: O(n)     — recursion stack can be at most n frames deep

class BruteForceRecursiveSolution:
    def canJump(self, nums: list[int]) -> bool:
        def can_reach(index):
            # Base case: reached or passed the last index
            if index >= len(nums) - 1:
                return True
            # Try every possible jump length from this position
            for jump in range(1, nums[index] + 1):
                if can_reach(index + jump):
                    return True  # found a valid path to the end
            return False  # no jump from here leads to the end

        return can_reach(0)


# ==============================================================================
# Approach 2: Top-Down Memoization
# ==============================================================================
# Time:  O(n^2) — each index computed once, each tries up to n jumps
# Space: O(n)   — memo dictionary + recursion stack, both up to n entries

class MemoizationSolution:
    def canJump(self, nums: list[int]) -> bool:
        memo = {}  # cache: index -> whether we can reach the end from here

        def can_reach(index):
            if index >= len(nums) - 1:
                return True
            if index in memo:
                return memo[index]  # already computed — skip redundant work
            # Try each jump length, short-circuit on the first success
            for jump in range(1, nums[index] + 1):
                if can_reach(index + jump):
                    memo[index] = True
                    return True
            memo[index] = False  # no jump from here works
            return False

        return can_reach(0)


# ==============================================================================
# Approach 3: Greedy from Right (Optimal)
# ==============================================================================
# Time:  O(n) — single right-to-left pass, constant work per element
# Space: O(1) — only one variable (goal) maintained

class GreedyFromRightSolution:
    def canJump(self, nums: list[int]) -> bool:
        goal = len(nums) - 1  # start with the last index as our target
        # Scan from right to left, pulling the goal closer to the start
        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= goal:
                goal = i  # this position can reach the goal, so it becomes the new goal
        return goal == 0  # can we reach the end starting from index 0?


# ==============================================================================
# LeetCode submission (uses the optimal greedy approach)
# ==============================================================================

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        goal = len(nums) - 1
        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        return goal == 0
