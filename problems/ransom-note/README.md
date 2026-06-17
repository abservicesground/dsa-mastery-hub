# Ransom Note (LeetCode #383)

## Problem Statement

Given two strings `ransomNote` and `magazine`, return true if `ransomNote` can be constructed by using the letters from `magazine`. Each letter in magazine can only be used once.

**Constraints:**
- 1 ≤ ransomNote.length, magazine.length ≤ 10⁵
- Both consist of lowercase English letters

## Examples

**Example 1:**
```
Input: ransomNote = "a", magazine = "b"
Output: false
```

**Example 2:**
```
Input: ransomNote = "aa", magazine = "aab"
Output: true (magazine has 2 a's, ransom needs 2)
```

## Solutions

### Approach 1 — Counter Subtraction

**Intuition**
Count letter frequencies in both strings. Check that magazine has at least as many of each letter as the ransom note needs.

**Code**
```python
def canConstruct(self, ransomNote, magazine):
    from collections import Counter
    return not (Counter(ransomNote) - Counter(magazine))
```

**Complexity**
- Time: O(m + n). Space: O(1) — at most 26 keys.

**When to use this approach**
- Best when: Python — Counter subtraction is elegant and handles everything.

---

### Approach 2 — Array Counting

**Intuition**
Use a fixed array of 26 integers. Count magazine characters, then decrement for each ransom note character. If any count goes negative, return false.

**Code**
```python
def canConstruct(self, ransomNote, magazine):
    counts = [0] * 26
    for c in magazine:
        counts[ord(c) - ord('a')] += 1
    for c in ransomNote:
        counts[ord(c) - ord('a')] -= 1
        if counts[ord(c) - ord('a')] < 0:
            return False
    return True
```

**Complexity**
- Time: O(m + n). Space: O(1).

**When to use this approach**
- Best when: language-agnostic, explicit about the logic.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Counter Subtraction | O(m+n) | O(1) | Pythonic one-liner |
| Array Counting | O(m+n) | O(1) | Explicit, any language |

## Key Takeaway

This is a frequency counting problem — can one multiset be formed from another? Counter subtraction in Python makes this trivial. The pattern generalizes to any "can you build X from the characters of Y" problem.

## Related Problems

- [Valid Anagram](../valid-anagram/) — #242 — Exact frequency match
- [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) — #387
- [Permutation in String](../permutation-in-string/) — #567
- [Group Anagrams](../group-anagrams/) — #49
