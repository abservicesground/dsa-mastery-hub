# ============================================================
# Problem: Reverse Bits (LeetCode #190)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Bit-by-Bit ---
# Time: O(1) — always 32 iterations | Space: O(1)
class BitByBitSolution:
    def reverseBits(self, n: int) -> int:
        result = 0
        for _ in range(32):
            # Shift result left to make room, OR with last bit of n
            result = (result << 1) | (n & 1)
            n >>= 1  # Move to next bit of n
        return result


# --- Approach 2: Divide and Conquer (Swap Halves) ---
# Time: O(1) | Space: O(1)
# Reverse by swapping progressively smaller halves: 16-bit, 8-bit, 4-bit, 2-bit, 1-bit
class DivideAndConquerSolution:
    def reverseBits(self, n: int) -> int:
        # Swap adjacent 16-bit halves
        n = ((n & 0xFFFF0000) >> 16) | ((n & 0x0000FFFF) << 16)
        # Swap adjacent 8-bit groups
        n = ((n & 0xFF00FF00) >> 8) | ((n & 0x00FF00FF) << 8)
        # Swap adjacent 4-bit groups
        n = ((n & 0xF0F0F0F0) >> 4) | ((n & 0x0F0F0F0F) << 4)
        # Swap adjacent 2-bit groups
        n = ((n & 0xCCCCCCCC) >> 2) | ((n & 0x33333333) << 2)
        # Swap adjacent 1-bit groups
        n = ((n & 0xAAAAAAAA) >> 1) | ((n & 0x55555555) << 1)
        return n


# --- LeetCode Submission ---
class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        for _ in range(32):
            result = (result << 1) | (n & 1)
            n >>= 1
        return result
