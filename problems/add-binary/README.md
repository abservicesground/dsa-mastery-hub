# Add Binary (LeetCode #67)

## Problem Statement

Given two binary strings `a` and `b`, return their sum as a binary string.

**Constraints:**
- 1 ≤ a.length, b.length ≤ 10⁴
- a and b consist only of '0' or '1'
- Each string does not contain leading zeros except "0" itself

## Examples

**Example 1:**
```
Input: a = "11", b = "1"
Output: "100"
```

**Example 2:**
```
Input: a = "1010", b = "1011"
Output: "10101"
```

## Solutions

### Approach 1 — Simulate Addition

**Intuition**
Add digit by digit from right to left, tracking carry. Same as grade-school addition but in base 2.

**Code**
```python
def addBinary(self, a, b):
    result = []
    carry = 0
    i, j = len(a) - 1, len(b) - 1
    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0: total += int(a[i]); i -= 1
        if j >= 0: total += int(b[j]); j -= 1
        result.append(str(total % 2))
        carry = total // 2
    return ''.join(reversed(result))
```

**Complexity**
- Time: O(max(m, n)). Space: O(max(m, n)) for the result.

**When to use this approach**
- Best when: standard approach. Works for any base, handles arbitrary length.
- Avoid when: Python built-ins are acceptable.

---

### Approach 2 — Built-in Conversion

**Intuition**
Convert to integers, add, convert back. Python handles arbitrary-precision integers natively.

**Code**
```python
def addBinary(self, a, b):
    return bin(int(a, 2) + int(b, 2))[2:]
```

**Complexity**
- Time: O(m + n). Space: O(max(m, n)).

**When to use this approach**
- Best when: quick solution, no overflow concerns (Python).
- Avoid when: interviewer wants manual implementation.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Simulate | O(max(m,n)) | O(max(m,n)) | Interview, any language |
| Built-in | O(m+n) | O(max(m,n)) | Python one-liner |

## Key Takeaway

Digit-by-digit addition with carry is a universal pattern that works for any base. The same template handles Add Two Numbers (linked list), Plus One, and Multiply Strings. The key is processing from least significant to most significant.

## Related Problems

- [Sum of Two Integers](../sum-of-two-integers/) — #371 — Bit manipulation
- [Plus One](https://leetcode.com/problems/plus-one/) — #66
- [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) — #2 — Linked list version
- [Multiply Strings](https://leetcode.com/problems/multiply-strings/) — #43
