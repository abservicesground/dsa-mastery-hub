# Bitwise AND of Numbers Range (LeetCode #201)

## Problem Statement

Given two integers `left` and `right` (left ≤ right), return the bitwise AND of all numbers in the range [left, right], inclusive.

**Constraints:**
- 0 ≤ left ≤ right ≤ 2³¹ - 1

## Examples

**Example 1:**
```
Input: left = 5, right = 7
Output: 4
5 = 101, 6 = 110, 7 = 111 → AND = 100 = 4
```

**Example 2:**
```
Input: left = 1, right = 2147483647
Output: 0
```

## Solutions

### Approach 1 — Common Prefix

**Intuition**
The bitwise AND of a range keeps only the common prefix bits of left and right. Any bit position where left and right differ will eventually see both 0 and 1 in the range, making that bit 0 in the AND result. Shift both numbers right until they're equal (finding the common prefix), then shift back.

**Code**
```python
def rangeBitwiseAnd(self, left, right):
    shift = 0
    while left != right:
        left >>= 1
        right >>= 1
        shift += 1
    return left << shift
```

**Complexity**
- Time: O(log n) — at most 31 iterations. Space: O(1).

**When to use this approach**
- Best when: always — elegant and optimal.

---

### Approach 2 — Brian Kernighan's Trick

**Intuition**
Repeatedly clear the rightmost set bit of right until right ≤ left. The remaining bits are the common prefix.

**Code**
```python
def rangeBitwiseAnd(self, left, right):
    while right > left:
        right &= right - 1  # Clear rightmost set bit
    return right
```

**Complexity**
- Time: O(log n). Space: O(1).

**When to use this approach**
- Best when: slightly faster in practice (fewer iterations).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Common Prefix | O(log n) | O(1) | Clear reasoning |
| Brian Kernighan | O(log n) | O(1) | Fewer iterations |

## Key Takeaway

The key insight is that AND-ing a range keeps only the common binary prefix of the endpoints. Any differing lower bits will cancel out. This is a pure bit manipulation problem disguised as a range operation.

## Related Problems

- [Number of 1 Bits](../number-of-1-bits/) — #191 — Brian Kernighan's trick
- [Counting Bits](../counting-bits/) — #338
- [Reverse Bits](../reverse-bits/) — #190
- [Sum of Two Integers](../sum-of-two-integers/) — #371
