# Length of Last Word (LeetCode #58)

## Problem Statement

Return the length of the last word in a string.

## Solutions

### Approach 1 — Strip and Split

**Code**
```python
def lengthOfLastWord(self, s):
    return len(s.strip().split()[-1])
```

**Complexity:** Time O(n), Space O(n).

## Related Problems
- [Reverse Words in a String](../reverse-words-in-a-string/) — #151
