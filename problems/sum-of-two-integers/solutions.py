# ============================================================
# Problem: Sum of Two Integers (LeetCode #371)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Bit Manipulation (Iterative) ---
# Time: O(1) — at most 32 iterations | Space: O(1)
# Note: Python has arbitrary-precision ints, so we mask to 32 bits.
class IterativeBitSolution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF      # 32-bit mask
        MAX_INT = 0x7FFFFFFF   # Max positive 32-bit int

        # Work in 32-bit space
        a &= MASK
        b &= MASK

        while b:
            # carry = bits where both a and b are 1, shifted left
            carry = ((a & b) << 1) & MASK
            # sum without carry = XOR
            a = (a ^ b) & MASK
            b = carry

        # If result > MAX_INT, it's negative in 32-bit two's complement
        return a if a <= MAX_INT else ~(a ^ MASK)


# --- Approach 2: Bit Manipulation (Recursive) ---
# Time: O(1) | Space: O(1) — recursion depth bounded by 32
class RecursiveBitSolution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF

        a &= MASK
        b &= MASK

        if b == 0:
            return a if a <= MAX_INT else ~(a ^ MASK)

        # Recurse: sum without carry, carry
        return self.getSum(a ^ b, ((a & b) << 1) & MASK)


# --- LeetCode Submission ---
class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF
        a &= MASK
        b &= MASK
        while b:
            carry = ((a & b) << 1) & MASK
            a = (a ^ b) & MASK
            b = carry
        return a if a <= MAX_INT else ~(a ^ MASK)
