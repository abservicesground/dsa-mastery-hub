# Reverse Bits (LeetCode #190)

## Problem Statement

Reverse the bits of a given 32-bit unsigned integer.

**Constraints:**
- Input is a 32-bit unsigned integer

**Follow-up:** If this function is called many times, how would you optimize it? (Answer: cache 8-bit or 16-bit chunk reversals in a lookup table.)

## Examples

**Example 1:**
```
Input:  n = 00000010100101000001111010011100 (43261596)
Output:   00111001011110000010100101000000 (964176192)
```

**Example 2:**
```
Input:  n = 11111111111111111111111111111101 (4294967293)
Output:   10111111111111111111111111111111 (3221225471)
```

## Solutions

### Approach 1 — Bit-by-Bit

**Intuition**
Process the input one bit at a time from right to left. For each bit, shift the result left and OR in the current bit. After 32 iterations, the bits are in reverse order.

**Algorithm**
1. Initialize result = 0.
2. Repeat 32 times:
   a. Shift result left by 1.
   b. OR result with the last bit of n (n & 1).
   c. Right-shift n by 1.
3. Return result.

**Code**
```python
def reverseBits(self, n: int) -> int:
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result
```

**Complexity**
- Time: O(1) — exactly 32 iterations regardless of input.
- Space: O(1) — single integer variable.

**When to use this approach**
- Best when: simplicity and correctness are the priority. Easy to implement under interview pressure.
- Avoid when: the function will be called millions of times and constant-factor optimization matters (use lookup table instead).

---

### Approach 2 — Divide and Conquer (Swap Halves)

**Intuition**
Reverse by recursively swapping halves. First swap the two 16-bit halves, then swap 8-bit groups within each half, then 4-bit, 2-bit, and finally adjacent bits. This mirrors how merge sort reverses order by recursive halving.

**Algorithm**
1. Swap left and right 16-bit halves.
2. Swap 8-bit groups within each 16-bit half.
3. Swap 4-bit nibbles within each 8-bit group.
4. Swap 2-bit pairs within each nibble.
5. Swap adjacent bits.

**Code**
```python
def reverseBits(self, n: int) -> int:
    n = ((n & 0xFFFF0000) >> 16) | ((n & 0x0000FFFF) << 16)
    n = ((n & 0xFF00FF00) >> 8)  | ((n & 0x00FF00FF) << 8)
    n = ((n & 0xF0F0F0F0) >> 4)  | ((n & 0x0F0F0F0F) << 4)
    n = ((n & 0xCCCCCCCC) >> 2)  | ((n & 0x33333333) << 2)
    n = ((n & 0xAAAAAAAA) >> 1)  | ((n & 0x55555555) << 1)
    return n
```

**Complexity**
- Time: O(1) — exactly 5 operations regardless of input.
- Space: O(1) — in-place bit manipulation.

**When to use this approach**
- Best when: you want to demonstrate advanced bit manipulation or need the fastest constant factor (5 ops vs 32 iterations).
- Avoid when: readability matters more than micro-optimization — the bitmasks are hard to remember.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Bit-by-Bit | O(1) — 32 ops | O(1) | Simple, interview-safe |
| Divide & Conquer | O(1) — 5 ops | O(1) | Maximum performance, advanced interviews |

## Key Takeaway

Bit reversal is a building block in algorithms like FFT and certain hashing schemes. The bit-by-bit approach is the go-to for interviews. The divide-and-conquer approach demonstrates a powerful technique — parallel prefix operations on bit groups — that generalizes to bit counting, bit interleaving, and other bit-level permutations.

## Related Problems

- [Number of 1 Bits](../number-of-1-bits/) — #191 — Companion bit manipulation problem
- [Counting Bits](../counting-bits/) — #338 — DP on bit properties
- [Missing Number](../missing-number/) — #268 — XOR-based bit trick
- [Power of Two](https://leetcode.com/problems/power-of-two/) — #231
- [Sum of Two Integers](../sum-of-two-integers/) — #371
