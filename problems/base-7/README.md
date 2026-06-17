# Base 7 (LeetCode #504)

## Problem Statement

Given an integer `num`, return a string of its base 7 representation.

**Constraints:**
- -10⁷ ≤ num ≤ 10⁷

## Examples

**Example 1:**
```
Input: num = 100
Output: "202"
100 = 2×49 + 0×7 + 2×1
```

**Example 2:**
```
Input: num = -7
Output: "-10"
```

## Solutions

### Approach 1 — Repeated Division

**Intuition**
Repeatedly divide by 7 and collect remainders (least significant digit first), then reverse. Handle negative numbers by converting to positive and prepending "-".

**Code**
```python
def convertToBase7(self, num):
    if num == 0: return "0"
    negative = num < 0
    num = abs(num)
    digits = []
    while num:
        digits.append(str(num % 7))
        num //= 7
    if negative: digits.append("-")
    return ''.join(reversed(digits))
```

**Complexity**
- Time: O(log₇ n). Space: O(log₇ n).

**When to use this approach**
- Best when: understanding base conversion. Works for any base.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Repeated Division | O(log n) | O(log n) | Universal base conversion |

## Key Takeaway

Base conversion via repeated division and modulo is the universal algorithm for converting between bases. The pattern: `digit = n % base`, `n = n // base`, collect digits in reverse.

## Related Problems

- [Add Binary](../add-binary/) — #67
- [Roman to Integer](../roman-to-integer/) — #13
- [Excel Sheet Column Title](https://leetcode.com/problems/excel-sheet-column-title/) — #168
