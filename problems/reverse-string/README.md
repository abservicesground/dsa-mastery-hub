# Reverse String (LeetCode #344)

## Problem Statement

Write a function that reverses a string in-place. The input is given as an array of characters `s`. Must be done with O(1) extra memory.

**Constraints:**
- 1 ≤ s.length ≤ 10⁵
- s[i] is a printable ASCII character

## Examples

**Example 1:**
```
Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]
```

**Example 2:**
```
Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]
```

## Solutions

### Approach 1 — Two Pointers

**Intuition**
Swap characters from both ends, moving inward until the pointers meet.

**Code**
```python
def reverseString(self, s):
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — this is the canonical in-place reversal.

---

### Approach 2 — Python Slice

**Intuition**
Use Python's slice assignment for a one-liner. Still O(1) extra space with slice assignment.

**Code**
```python
def reverseString(self, s):
    s[:] = s[::-1]
```

**Complexity**
- Time: O(n). Space: O(n) for the temporary reversed list, though `s[:]` avoids creating a new list object.

**When to use this approach**
- Best when: Python-specific, code golf.
- Avoid when: interviewer expects manual implementation.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Two Pointers | O(n) | O(1) | Interview answer |
| Python Slice | O(n) | O(n) | Quick Python solution |

## Key Takeaway

In-place reversal via two pointers converging from both ends is one of the most fundamental array operations. It's a building block for reversing linked lists, rotating arrays, and palindrome checks.

## Related Problems

- [Valid Palindrome](../valid-palindrome/) — #125
- [Reverse Linked List](../reverse-linked-list/) — #206
- [Reverse String II](https://leetcode.com/problems/reverse-string-ii/) — #541
- [Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) — #151
