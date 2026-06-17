# Palindrome Number (LeetCode #9)

## Problem Statement

Given an integer x, return true if x is a palindrome. Negative numbers are not palindromes.

**Constraints:**
- -2³¹ ≤ x ≤ 2³¹ - 1

## Examples

**Example 1:**
```
Input: x = 121
Output: true
```

**Example 2:**
```
Input: x = -121
Output: false
```

## Solutions

### Approach 1 — Reverse Half

**Intuition**
Reverse only the second half of the number. Compare the first half with the reversed second half. Avoids overflow and string conversion.

**Code**
```python
def isPalindrome(self, x):
    if x < 0 or (x % 10 == 0 and x != 0):
        return False
    reversed_half = 0
    while x > reversed_half:
        reversed_half = reversed_half * 10 + x % 10
        x //= 10
    return x == reversed_half or x == reversed_half // 10
```

**Complexity**
- Time: O(log n). Space: O(1).

---

### Approach 2 — String Comparison

**Code**
```python
def isPalindrome(self, x):
    s = str(x)
    return s == s[::-1]
```

**Complexity**
- Time: O(log n). Space: O(log n).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Reverse Half | O(log n) | O(1) | No string conversion |
| String | O(log n) | O(log n) | Simple |

## Key Takeaway

The "reverse half" trick avoids both overflow and string conversion. The loop runs until the reversed portion is ≥ the remaining portion. For odd-length numbers, we discard the middle digit via `reversed_half // 10`.

## Related Problems

- [Palindromic Substrings](../palindromic-substrings/) — #647
- [Longest Palindromic Substring](../longest-palindromic-substring/) — #5
- [Valid Palindrome](../valid-palindrome/) — #125
