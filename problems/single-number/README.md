# Single Number (LeetCode #136)

## Problem Statement

Given a non-empty array of integers where every element appears twice except one, find that single one. Must use O(1) extra space.

**Constraints:**
- 1 ≤ nums.length ≤ 3 × 10⁴
- -3 × 10⁴ ≤ nums[i] ≤ 3 × 10⁴
- Every element appears exactly twice except one

## Examples

**Example 1:**
```
Input: nums = [2,2,1]
Output: 1
```

**Example 2:**
```
Input: nums = [4,1,2,1,2]
Output: 4
XOR: 4^1^2^1^2 = 4^(1^1)^(2^2) = 4^0^0 = 4
```

## Solutions

### Approach 1 — XOR

**Intuition**
XOR of a number with itself is 0. XOR of a number with 0 is the number. XOR all elements: pairs cancel out, leaving the single number.

**Code**
```python
def singleNumber(self, nums):
    result = 0
    for num in nums:
        result ^= num
    return result
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — meets the O(1) space requirement elegantly.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| XOR | O(n) | O(1) | Only approach needed |

## Key Takeaway

XOR's self-cancellation property (a ^ a = 0) makes it the perfect tool for "find the element that appears an odd number of times." This extends to variations like Single Number II (appears 3 times) and Single Number III (two single numbers), though those need more sophisticated bit manipulation.

## Related Problems

- [Number of 1 Bits](../number-of-1-bits/) — #191 — Bit manipulation
- [Counting Bits](../counting-bits/) — #338
- [Missing Number](../missing-number/) — #268 — XOR or math
- [Reverse Bits](../reverse-bits/) — #190
