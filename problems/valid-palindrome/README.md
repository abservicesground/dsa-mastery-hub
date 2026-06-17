# Valid Palindrome (LeetCode #125)

## Problem Statement

A phrase is a palindrome if, after converting all uppercase letters to lowercase and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and digits.

Given a string `s`, return `true` if it is a palindrome, or `false` otherwise.

**Constraints:**
- 1 ≤ s.length ≤ 2 × 10⁵
- `s` consists only of printable ASCII characters

## Examples

**Example 1:**
```
Input: s = "A man, a plan, a canal: Panama"
Output: true

Cleaned: "amanaplanacanalpanama" → palindrome
```

**Example 2:**
```
Input: s = "race a car"
Output: false

Cleaned: "raceacar" → not a palindrome (r≠a at position 3 from each end)
```

**Example 3:**
```
Input: s = " "
Output: true

Cleaned: "" → empty string is a palindrome
```

## Solutions

### Approach 1 — Filter + Compare

**Intuition**
Build a new string containing only lowercase alphanumeric characters, then check if it equals its reverse. Simple and Pythonic.

**Algorithm**
1. Filter out non-alphanumeric characters and convert to lowercase.
2. Compare the cleaned string with its reverse.

**Code**
```python
def isPalindrome(self, s: str) -> bool:
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    return cleaned == cleaned[::-1]
```

**Complexity**
- Time: O(n) — one pass to filter, one to reverse, one to compare.
- Space: O(n) — the cleaned string.

**When to use this approach**
- Best when: code clarity is the priority. This is a one-liner in Python and hard to get wrong.
- Avoid when: space must be O(1), or the string is very large and you want to avoid the extra allocation.

---

### Approach 2 — Two Pointers

**Intuition**
Use two pointers from both ends, skipping non-alphanumeric characters. Compare characters in-place without building a new string.

**Algorithm**
1. Initialize left = 0, right = len(s) - 1.
2. While left < right:
   a. Skip non-alnum chars from left.
   b. Skip non-alnum chars from right.
   c. If s[left].lower() ≠ s[right].lower(), return false.
   d. Move both pointers inward.
3. Return true.

**Code**
```python
def isPalindrome(self, s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
```

**Complexity**
- Time: O(n) — each character visited at most once.
- Space: O(1) — only two pointer variables.

**When to use this approach**
- Best when: O(1) space is required, or you want to demonstrate two-pointer technique.
- Avoid when: the filter approach is cleaner for your codebase and space isn't a concern.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Filter + Compare | O(n) | O(n) | Simplest, most Pythonic |
| Two Pointers | O(n) | O(1) | Space-efficient, demonstrates technique |

## Key Takeaway

The two-pointer palindrome check is a fundamental pattern — skip invalid characters in-place rather than building a cleaned copy. This saves O(n) space and is the technique interviewers expect. The "skip non-valid, then compare" template generalizes to any palindrome variant with filtering rules.

## Related Problems

- [Valid Palindrome II](https://leetcode.com/problems/valid-palindrome-ii/) — #680 — Allow at most one deletion
- [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) — #234 — Two pointers on a linked list
- [Longest Palindromic Substring](../longest-palindromic-substring/) — #5
- [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) — #647
- [3Sum](../three-sum/) — #15 — Another classic two-pointer problem
