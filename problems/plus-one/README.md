# Plus One (LeetCode #66)

## Problem Statement

Given a large integer represented as an array of digits, increment it by one. The digits are ordered from most significant to least significant.

**Constraints:**
- 1 ≤ digits.length ≤ 100
- 0 ≤ digits[i] ≤ 9
- No leading zeros (except the number 0 itself)

## Examples

**Example 1:**
```
Input: digits = [1,2,3]
Output: [1,2,4]
```

**Example 2:**
```
Input: digits = [9,9,9]
Output: [1,0,0,0]
```

## Solutions

### Approach 1 — Right-to-Left Carry

**Intuition**
Start from the last digit. If it's less than 9, increment and return. Otherwise, set to 0 and carry. If all digits were 9, prepend 1.

**Code**
```python
def plusOne(self, digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits
```

**Complexity**
- Time: O(n). Space: O(1) in-place (O(n) if all 9s).

**When to use this approach**
- Best when: always — clean and efficient.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Right-to-Left Carry | O(n) | O(1) | Only approach needed |

## Key Takeaway

This is addition simulation. The early return when a digit < 9 avoids unnecessary work — most increments don't carry at all. The only edge case is all 9s (e.g., 999 → 1000), handled by prepending 1 to an array of all 0s.

## Related Problems

- [Add Binary](../add-binary/) — #67 — Similar carry logic
- [Merge Sorted Array](../merge-sorted-array/) — #88
