# Roman to Integer (LeetCode #13)

## Problem Statement

Convert a Roman numeral string to an integer. Roman numerals use symbols I(1), V(5), X(10), L(50), C(100), D(500), M(1000). When a smaller value appears before a larger value, it's subtracted (e.g., IV = 4).

**Constraints:**
- 1 ≤ s.length ≤ 15
- s contains only 'I', 'V', 'X', 'L', 'C', 'D', 'M'
- s is a valid Roman numeral in range [1, 3999]

## Examples

**Example 1:**
```
Input: s = "III"
Output: 3
```

**Example 2:**
```
Input: s = "MCMXCIV"
Output: 1994
M=1000, CM=900, XC=90, IV=4 → 1994
```

## Solutions

### Approach 1 — Right to Left

**Intuition**
Scan from right to left. If the current value is less than the previous value, subtract it; otherwise add it. This naturally handles all subtraction cases (IV, IX, XL, XC, CD, CM).

**Code**
```python
def romanToInt(self, s):
    vals = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    result = 0
    prev = 0
    for c in reversed(s):
        curr = vals[c]
        result += curr if curr >= prev else -curr
        prev = curr
    return result
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: cleanest logic — one rule handles all subtraction cases.

---

### Approach 2 — Left to Right with Lookahead

**Intuition**
Scan left to right. If current value < next value, subtract current; otherwise add it.

**Code**
```python
def romanToInt(self, s):
    vals = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    result = 0
    for i in range(len(s)):
        if i + 1 < len(s) and vals[s[i]] < vals[s[i+1]]:
            result -= vals[s[i]]
        else:
            result += vals[s[i]]
    return result
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: left-to-right feels more natural.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Right to Left | O(n) | O(1) | Elegant, no lookahead |
| Left to Right | O(n) | O(1) | Intuitive direction |

## Key Takeaway

The subtraction rule in Roman numerals is elegantly captured by comparing adjacent values. Right-to-left traversal avoids the need for lookahead entirely. This is a good example of how traversal direction can simplify logic.

## Related Problems

- [Integer to Roman](https://leetcode.com/problems/integer-to-roman/) — #12 — Reverse conversion
- [Add Binary](../add-binary/) — #67
- [Plus One](https://leetcode.com/problems/plus-one/) — #66
