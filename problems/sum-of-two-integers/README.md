# Sum of Two Integers (LeetCode #371)

## Problem Statement

Given two integers `a` and `b`, return their sum without using the `+` or `-` operators.

**Constraints:**
- -1000 ≤ a, b ≤ 1000

## Examples

**Example 1:**
```
Input: a = 1, b = 2
Output: 3

Binary: 01 XOR 10 = 11 (3), carry = 00. Done.
```

**Example 2:**
```
Input: a = 2, b = 3
Output: 5

Step 1: a=10, b=11 → XOR=01, carry=(10 & 11)<<1 = 100
Step 2: a=001, b=100 → XOR=101, carry=000. Done → 5.
```

**Example 3:**
```
Input: a = -1, b = 1
Output: 0

In 32-bit: a=0xFFFFFFFF, b=0x00000001
XOR=0xFFFFFFFE, carry=0x00000002
... eventually carry becomes 0, a=0x00000000 → 0.
```

## Solutions

### Approach 1 — Bit Manipulation (Iterative)

**Intuition**
Addition at the bit level is: XOR gives the sum without carry, AND gives the carry bits (which need to be shifted left by 1 and added again). Repeat until there's no carry. This is exactly how a ripple-carry adder works in hardware.

In Python, integers have arbitrary precision, so we must mask to 32 bits to ensure the carry eventually reaches zero for negative numbers.

**Algorithm**
1. Mask both a and b to 32 bits.
2. While b (carry) is non-zero:
   a. Compute carry = (a AND b) << 1, masked to 32 bits.
   b. Compute a = a XOR b, masked to 32 bits.
   c. Set b = carry.
3. Convert back from unsigned 32-bit to Python signed int if needed.

**Code**
```python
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
```

**Complexity**
- Time: O(1) — at most 32 iterations since carry propagates at most 32 bits.
- Space: O(1) — only integer variables.

**When to use this approach**
- Best when: you need the standard iterative solution. Clear loop structure makes the carry propagation visible.
- Avoid when: you prefer the recursive formulation for brevity.

---

### Approach 2 — Bit Manipulation (Recursive)

**Intuition**
Same logic as iterative but expressed as recursion: `getSum(a XOR b, (a AND b) << 1)`. Base case: when carry (b) is 0, return a.

**Algorithm**
1. Base case: if b == 0, return a (converted from 32-bit unsigned if needed).
2. Recurse with a = a XOR b, b = (a AND b) << 1.

**Code**
```python
def getSum(self, a: int, b: int) -> int:
    MASK = 0xFFFFFFFF
    MAX_INT = 0x7FFFFFFF
    a &= MASK
    b &= MASK
    if b == 0:
        return a if a <= MAX_INT else ~(a ^ MASK)
    return self.getSum(a ^ b, ((a & b) << 1) & MASK)
```

**Complexity**
- Time: O(1) — at most 32 recursive calls.
- Space: O(1) — recursion depth bounded by 32.

**When to use this approach**
- Best when: you want a concise, elegant solution.
- Avoid when: iterative is safer in interviews (no stack overflow concern in other languages).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Iterative | O(1) | O(1) | Interview default, explicit carry loop |
| Recursive | O(1) | O(1) | Concise alternative |

## Key Takeaway

Addition without arithmetic operators reduces to: XOR = sum without carry, AND + left shift = carry. Repeat until carry is zero. This is literally how binary adders work in hardware. In Python specifically, the 32-bit masking is essential because Python's arbitrary-precision integers would make the carry loop infinite for negative numbers.

## Related Problems

- [Number of 1 Bits](../number-of-1-bits/) — #191 — Bit manipulation fundamentals
- [Counting Bits](../counting-bits/) — #338 — DP on bit properties
- [Reverse Bits](../reverse-bits/) — #190 — Bit-level operations
- [Missing Number](../missing-number/) — #268 — XOR trick
- [Single Number](https://leetcode.com/problems/single-number/) — #136 — XOR cancellation
