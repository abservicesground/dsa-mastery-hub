# ============================================================
# Problem: Car Fleet (LeetCode #853)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Sort + Stack ---
# Time: O(n log n) | Space: O(n)
class SortStackSolution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        # Sort by position descending (closest to target first)
        cars = sorted(zip(position, speed), reverse=True)
        stack = []  # Stack of arrival times

        for pos, spd in cars:
            arrival_time = (target - pos) / spd
            # New fleet only if this car arrives LATER than the one ahead
            if not stack or arrival_time > stack[-1]:
                stack.append(arrival_time)

        return len(stack)


# --- LeetCode Submission ---
class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        stack = []
        for pos, spd in cars:
            arrival = (target - pos) / spd
            if not stack or arrival > stack[-1]:
                stack.append(arrival)
        return len(stack)
