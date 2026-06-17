# ============================================================
# Problem: Counting Bits (LeetCode #338)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Pop Count Per Number ---
# Time: O(n * log n) | Space: O(1) extra
class PopCountSolution:
    def countBits(self, n: int) -> list[int]:
        result = []
        for num in range(n + 1):
            # Count 1-bits by repeatedly clearing the lowest set bit
            count = 0
            temp = num
            while temp:
                temp &= temp - 1  # Clear lowest set bit
                count += 1
            result.append(count)
        return result


# --- Approach 2: DP with Right Shift ---
# Time: O(n) | Space: O(1) extra
# Recurrence: bits(i) = bits(i >> 1) + (i & 1)
# i >> 1 drops the last bit, i & 1 checks if last bit is 1
class RightShiftDPSolution:
    def countBits(self, n: int) -> list[int]:
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            # Number of 1s in i = number of 1s in i//2 + last bit of i
            dp[i] = dp[i >> 1] + (i & 1)
        return dp


# --- Approach 3: DP with Last Set Bit ---
# Time: O(n) | Space: O(1) extra
# Recurrence: bits(i) = bits(i & (i-1)) + 1
# i & (i-1) clears the lowest set bit, so it has exactly one fewer 1-bit
class LastSetBitDPSolution:
    def countBits(self, n: int) -> list[int]:
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            # i & (i-1) has one fewer set bit than i
            dp[i] = dp[i & (i - 1)] + 1
        return dp


# --- LeetCode Submission ---
class Solution:
    def countBits(self, n: int) -> list[int]:
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            dp[i] = dp[i >> 1] + (i & 1)
        return dp
