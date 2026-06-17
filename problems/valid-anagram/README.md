# Valid Anagram

**LeetCode #242** | Easy | Hash Table, String, Sorting

## Problem Statement

Given two strings `s` and `t`, determine whether `t` is an anagram of `s`. Two strings are anagrams if they contain exactly the same characters with exactly the same frequencies, just possibly in a different order.

**Constraints:**
- `1 <= s.length, t.length <= 5 * 10^4`
- `s` and `t` consist of lowercase English letters.

**Follow-up:** What if the inputs contain Unicode characters? The fixed-size array approach (Approach 3) would no longer work because the character set is unbounded. You would need a hash map (Approach 2) to handle arbitrary Unicode code points.

---

## Examples

### Example 1

**Input:** `s = "anagram"`, `t = "nagaram"`
**Output:** `true`

**Trace:**
- Both strings have length 7 — lengths match, so we proceed.
- Character frequencies in `s`: `{a: 3, n: 1, g: 1, r: 1, m: 1}`.
- Character frequencies in `t`: `{n: 1, a: 3, g: 1, r: 1, m: 1}`.
- The frequency maps are identical, so `t` is an anagram of `s`.

### Example 2

**Input:** `s = "rat"`, `t = "car"`
**Output:** `false`

**Trace:**
- Both strings have length 3 — lengths match, so we proceed.
- Character frequencies in `s`: `{r: 1, a: 1, t: 1}`.
- Character frequencies in `t`: `{c: 1, a: 1, r: 1}`.
- `s` has `t: 1` but `t` has `c: 1` — the maps differ, so this is not an anagram.

### Example 3

**Input:** `s = "ab"`, `t = "a"`
**Output:** `false`

**Trace:**
- `len(s) = 2`, `len(t) = 1` — lengths differ, so we immediately return `false` without further comparison.

---

## Solutions

### Approach 1 — Sorting

**Intuition**

Two strings are anagrams if and only if they produce the same string when their characters are sorted. Sorting rearranges both strings into a canonical form, and if those canonical forms match, the character frequencies must be identical.

**Algorithm**

1. If `len(s) != len(t)`, return `False` immediately (different lengths can never be anagrams).
2. Sort both strings.
3. Compare the sorted results — if equal, return `True`; otherwise `False`.

**Code**

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return sorted(s) == sorted(t)
```

**Complexity**

- **Time: O(n log n)** — Sorting each string of length n takes O(n log n). The comparison afterwards is O(n), which is absorbed by the sort.
- **Space: O(n)** — `sorted()` creates a new list of n characters for each string.

**When to use this approach**

- **Best when:** You want a concise, easy-to-remember solution and don't need optimal time complexity. Good for quick prototyping or when n is small.
- **Avoid when:** Performance matters — O(n log n) is slower than the O(n) alternatives for large inputs.

---

### Approach 2 — Hash Map / Counter

**Intuition**

Instead of sorting, count the frequency of every character in each string and compare the two frequency maps. If every character appears the same number of times in both strings, they are anagrams. Python's `collections.Counter` does this in one line.

**Algorithm**

1. If `len(s) != len(t)`, return `False` immediately.
2. Build a frequency counter for `s` and a frequency counter for `t`.
3. Compare the two counters — if equal, return `True`; otherwise `False`.

**Code**

```python
from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return Counter(s) == Counter(t)
```

**Complexity**

- **Time: O(n)** — Building each `Counter` iterates through n characters, and comparing two `Counter` objects with at most 26 keys is O(1) relative to n (O(k) where k is the alphabet size, but k <= 26 here).
- **Space: O(n)** — Each `Counter` stores up to n entries. In practice at most 26 entries for lowercase English, but the `Counter` object itself has O(n) overhead for construction.

**When to use this approach**

- **Best when:** You need O(n) time and want clean, Pythonic code. Also the right choice for **Unicode inputs** (the follow-up), since the hash map handles any character set without modification.
- **Avoid when:** You want minimal space overhead and the character set is small and fixed — the array approach below avoids hash map overhead entirely.

---

### Approach 3 — Fixed Array (26 Slots)

**Intuition**

Since the input is restricted to lowercase English letters (a fixed alphabet of 26), we can replace the hash map with a simple integer array of size 26. Increment counts for characters in `s` and decrement for characters in `t`. If every slot ends at zero, the strings are anagrams.

**Algorithm**

1. If `len(s) != len(t)`, return `False` immediately.
2. Create an array `counts` of 26 zeros, one slot per letter.
3. Iterate through both strings simultaneously:
   - For each character in `s`, increment `counts[ord(c) - ord('a')]`.
   - For each character in `t`, decrement `counts[ord(c) - ord('a')]`.
4. If all values in `counts` are zero, return `True`; otherwise `False`.

**Code**

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts = [0] * 26
        for i in range(len(s)):
            counts[ord(s[i]) - ord('a')] += 1
            counts[ord(t[i]) - ord('a')] -= 1
        return all(c == 0 for c in counts)
```

**Complexity**

- **Time: O(n)** — A single pass through both strings (n iterations), plus a final scan of the 26-element array, which is O(1).
- **Space: O(1)** — The array is always exactly 26 integers, independent of input size. No hash map overhead.

**When to use this approach**

- **Best when:** The character set is small and fixed (lowercase English, uppercase English, digits, etc.). This is the most space-efficient O(n) solution and avoids hash map overhead.
- **Avoid when:** The character set is large or unbounded (Unicode). A 26-slot array cannot handle arbitrary code points — use Approach 2 instead.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Sorting | O(n log n) | O(n) | Simplicity, small inputs |
| Hash Map / Counter | O(n) | O(n) | General case, Unicode support |
| Fixed Array (26 slots) | O(n) | O(1) | Fixed alphabet, minimal overhead |

---

## Key Takeaway

Valid Anagram illustrates the **frequency counting** pattern: two sequences are equivalent under reordering if and only if they share the same frequency distribution. The choice between a hash map and a fixed array hinges on whether the character set is bounded. When it is (26 lowercase letters), a fixed array gives O(1) space and avoids hashing overhead. When it is not (Unicode), a hash map generalizes seamlessly. This frequency-counting technique recurs in problems about permutations, substring matching, and group anagrams.

---

## Related Problems

- **[49. Group Anagrams](https://leetcode.com/problems/group-anagrams/)** — Groups strings by their sorted form or character-count signature.
- **[438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/)** — Sliding window + frequency counting to find anagram substrings.
- **[567. Permutation in String](https://leetcode.com/problems/permutation-in-string/)** — Check if any permutation of one string is a substring of another (sliding window variant).
- **[383. Ransom Note](https://leetcode.com/problems/ransom-note/)** — One-directional frequency check (ransom note characters must be a subset of magazine characters).
- **[205. Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/)** — Character mapping instead of counting, but same structural comparison idea.
