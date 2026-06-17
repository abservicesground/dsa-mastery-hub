"""
Number of 1 Bits — LeetCode #191 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches for counting set bits (Hamming weight)
in an unsigned 32-bit integer.
"""


# ==============================================================================
# Approach 1: Bit Shift and Check Each Bit
# ==============================================================================
# Time:  O(32) = O(1) — always examines all 32 bit positions
# Space: O(1)         — only a counter variable

class BitShiftSolution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        for _ in range(32):            # examine each of the 32 bit positions
            count += n & 1             # add 1 if the least-significant bit is set
            n >>= 1                    # shift right to bring the next bit into position
        return count


# ==============================================================================
# Approach 2: Brian Kernighan's Bit Trick (Baseline)
# ==============================================================================
# Time:  O(k) — where k is the number of set bits (at most 32)
# Space: O(1) — only a counter variable
#
# Key insight: n & (n - 1) clears the lowest set bit of n.
# Example: n = 12 (1100), n-1 = 11 (1011), n & (n-1) = 8 (1000)
# This means the loop runs exactly k times — once per set bit.

class BrianKernighanSolution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n:                       # loop until all bits are cleared
            n = n & (n - 1)            # clear the lowest set bit
            count += 1                 # one more 1-bit has been counted
        return count


# ==============================================================================
# Approach 3: Built-in Count
# ==============================================================================
# Time:  O(32) = O(1) — bin() produces at most 32 digits, count() scans once
# Space: O(32) = O(1) — the binary string is at most 34 characters ("0b" + 32 bits)

class BuiltInSolution:
    def hammingWeight(self, n: int) -> int:
        return bin(n).count('1')       # convert to binary string, count '1' chars


# ==============================================================================
# LeetCode submission (uses Brian Kernighan's trick — the optimal approach)
# ==============================================================================

class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n:
            n = n & (n - 1)
            count += 1
        return count
