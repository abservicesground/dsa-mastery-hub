# String to Integer (atoi) (LeetCode #8)

## Problem Statement

Implement the myAtoi(string s) function, which converts a string to a 32-bit signed integer. Handle leading whitespace, optional +/- sign, digits, and clamp to [-2³¹, 2³¹-1].

**Constraints:**
- 0 ≤ s.length ≤ 200
- s consists of English letters, digits, ' ', '+', '-', '.'

## Examples

**Example 1:**
```
Input: s = "   -42"
Output: -42
```

## Solutions

### Approach 1 — Linear Scan

**Code**
```python
def myAtoi(self, s):
    s = s.lstrip()
    if not s: return 0
    sign = 1
    i = 0
    if s[0] in '+-':
        sign = -1 if s[0] == '-' else 1
        i = 1
    result = 0
    while i < len(s) and s[i].isdigit():
        result = result * 10 + int(s[i])
        i += 1
    result *= sign
    return max(-2**31, min(2**31 - 1, result))
```

**Complexity**
- Time: O(n). Space: O(1).

## Key Takeaway

This is a parsing problem. The challenge is handling edge cases systematically: whitespace, sign, non-digit characters, and 32-bit overflow clamping.

## Related Problems

- [Roman to Integer](../roman-to-integer/) — #13
- [Reverse Integer](https://leetcode.com/problems/reverse-integer/) — #7
