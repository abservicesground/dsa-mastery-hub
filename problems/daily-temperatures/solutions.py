"""
Daily Temperatures — LeetCode #739 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: brute force and monotonic decreasing stack.
"""


# ==============================================================================
# Approach 1: Brute Force
# ==============================================================================
# Time:  O(n^2) — for each day, scan forward through remaining days
# Space: O(1)   — no extra space beyond the output array

class BruteForceSolution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n  # default 0 means "no warmer day found"

        for i in range(n):
            # Scan every future day looking for a strictly warmer temperature
            for j in range(i + 1, n):
                if temperatures[j] > temperatures[i]:
                    answer[i] = j - i  # number of days to wait
                    break  # stop at the first warmer day

        return answer


# ==============================================================================
# Approach 2: Monotonic Decreasing Stack
# ==============================================================================
# Time:  O(n) — each index is pushed and popped at most once (2n operations)
# Space: O(n) — stack can hold up to n indices in the worst case

class MonotonicStackSolution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n
        stack = []  # stores indices; temperatures at these indices are decreasing

        for i in range(n):
            # Pop all indices whose temperature is beaten by the current day
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev_idx = stack.pop()
                answer[prev_idx] = i - prev_idx  # days waited = current - previous

            # Current day hasn't found its warmer day yet — push onto stack
            stack.append(i)

        # Any indices still on the stack never found a warmer day (answer stays 0)
        return answer


# ==============================================================================
# LeetCode submission (uses the monotonic stack approach)
# ==============================================================================

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n
        stack = []
        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev_idx = stack.pop()
                answer[prev_idx] = i - prev_idx
            stack.append(i)
        return answer
