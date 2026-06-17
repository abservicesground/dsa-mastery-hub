# Permutation in String (LeetCode #567)

## Problem Statement

Given two strings `s1` and `s2`, return `true` if `s2` contains a permutation of `s1` (i.e., one of s1's permutations is a substring of s2).

**Constraints:**
- 1 ≤ s1.length, s2.length ≤ 10⁴
- s1 and s2 consist of lowercase English letters

## Examples

**Example 1:**
```
Input: s1 = "ab", s2 = "eidbaooo"
Output: true

s2 contains "ba" (starting at index 3), which is a permutation of "ab".
```

**Example 2:**
```
Input: s1 = "ab", s2 = "eidboaoo"
Output: false
```

## Solutions

### Approach 1 — Sliding Window with Counter Comparison

**Intuition**
A permutation of s1 is any substring with the same character frequencies. Slide a window of size len(s1) across s2 and compare frequency counts at each position.

**Algorithm**
1. Count character frequencies in s1.
2. Initialize window counter for first len(s1) characters of s2.
3. Slide window: add new char, remove old char, compare counters.

**Code**
```python
def checkInclusion(self, s1, s2):
    if len(s1) > len(s2): return False
    s1_count = Counter(s1)
    window = Counter(s2[:len(s1)])
    if s1_count == window: return True
    for i in range(len(s1), len(s2)):
        window[s2[i]] += 1
        old = s2[i - len(s1)]
        window[old] -= 1
        if window[old] == 0: del window[old]
        if s1_count == window: return True
    return False
```

**Complexity**
- Time: O(n) — sliding window with O(26) counter comparison per step.
- Space: O(1) — counters have at most 26 keys.

**When to use this approach**
- Best when: simplicity matters. Counter comparison is clean and readable.
- Avoid when: you want true O(1) per-step (counter comparison is O(26) technically).

---

### Approach 2 — Sliding Window with Matches Count

**Intuition**
Instead of comparing full counters each step, maintain a `matches` count tracking how many of the 26 characters have matching frequencies. When matches == 26, we've found a permutation. Each window slide updates at most 2 characters, so matches changes in O(1).

**Algorithm**
1. Initialize frequency arrays and count initial matches.
2. Slide window: update frequencies for added/removed chars, adjust matches count.
3. Return true when matches reaches 26.

**Code**
```python
def checkInclusion(self, s1, s2):
    if len(s1) > len(s2): return False
    s1_count = [0] * 26
    win_count = [0] * 26
    for c in s1: s1_count[ord(c)-97] += 1
    for c in s2[:len(s1)]: win_count[ord(c)-97] += 1
    matches = sum(1 for i in range(26) if s1_count[i] == win_count[i])
    for i in range(len(s1), len(s2)):
        if matches == 26: return True
        idx = ord(s2[i]) - 97
        win_count[idx] += 1
        if win_count[idx] == s1_count[idx]: matches += 1
        elif win_count[idx] == s1_count[idx] + 1: matches -= 1
        idx = ord(s2[i-len(s1)]) - 97
        win_count[idx] -= 1
        if win_count[idx] == s1_count[idx]: matches += 1
        elif win_count[idx] == s1_count[idx] - 1: matches -= 1
    return matches == 26
```

**Complexity**
- Time: O(n) — true O(1) per window slide.
- Space: O(1) — two fixed arrays of size 26.

**When to use this approach**
- Best when: you want optimal constant factor performance.
- Avoid when: the counter approach is already fast enough and easier to read.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Counter Comparison | O(26n) | O(1) | Clean, readable |
| Matches Count | O(n) | O(1) | True O(1) per step |

## Key Takeaway

Fixed-size sliding window with frequency counting is the standard technique for "find anagram/permutation in string." The matches optimization — tracking how many characters already have correct frequency — converts the O(26) comparison into O(1), which is the technique Minimum Window Substring (#76) builds on.

## Related Problems

- [Minimum Window Substring](../minimum-window-substring/) — #76 — Variable-size window, harder
- [Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) — #438 — Return all positions
- [Longest Substring Without Repeating Characters](../longest-substring-without-repeating-characters/) — #3
- [Longest Repeating Character Replacement](../longest-repeating-character-replacement/) — #424
- [Valid Anagram](../valid-anagram/) — #242
