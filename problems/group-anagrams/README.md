# Group Anagrams

**LeetCode #49** | Medium | Array, Hash Table, String, Sorting

## Problem Statement

Given an array of strings `strs`, group the strings that are anagrams of each other together. An anagram is a word formed by rearranging the letters of another word, using every original letter exactly once. The groups can be returned in any order, and the strings within each group can appear in any order.

**Constraints:**
- `1 <= strs.length <= 10^4`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters only.

---

## Examples

### Example 1

**Input:** `strs = ["eat", "tea", "tan", "ate", "nat", "bat"]`
**Output:** `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]`

**Trace:**
- Process `"eat"`: sort its letters to get key `"aet"`. Map: `{"aet": ["eat"]}`.
- Process `"tea"`: sorted key is `"aet"`. Same key as `"eat"`. Map: `{"aet": ["eat", "tea"]}`.
- Process `"tan"`: sorted key is `"ant"`. New group. Map: `{..., "ant": ["tan"]}`.
- Process `"ate"`: sorted key is `"aet"`. Joins the first group. Map: `{"aet": ["eat", "tea", "ate"], ...}`.
- Process `"nat"`: sorted key is `"ant"`. Joins `"tan"`'s group. Map: `{..., "ant": ["tan", "nat"]}`.
- Process `"bat"`: sorted key is `"abt"`. New group. Map: `{..., "abt": ["bat"]}`.
- Return all groups: `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]`.

### Example 2

**Input:** `strs = [""]`
**Output:** `[[""]]`

**Trace:**
- Process `""`: sorting an empty string yields `""`. Map: `{"": [""]}`.
- Return `[[""]]`. The empty string forms its own group.

### Example 3

**Input:** `strs = ["a"]`
**Output:** `[["a"]]`

**Trace:**
- Process `"a"`: sorted key is `"a"`. Map: `{"a": ["a"]}`.
- Return `[["a"]]`. A single-character string is an anagram only of itself.

---

## Solutions

### Approach 1 — Sorted Key

**Intuition**

Two strings are anagrams if and only if they contain the same characters in the same frequencies. Sorting each string produces a canonical form: all anagrams sort to the identical string. By using this sorted string as a dictionary key, every anagram naturally maps to the same bucket.

**Algorithm**

1. Create a `defaultdict(list)` to map each canonical key to its list of anagrams.
2. For each string `s` in the input:
   - Sort the characters of `s` and join them into a key string.
   - Append `s` to the list stored under that key.
3. Return all the lists (the dictionary values).

**Code**

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = defaultdict(list)
        for s in strs:
            key = ''.join(sorted(s))
            ans[key].append(s)
        return list(ans.values())
```

**Complexity**

- **Time: O(n * m log m)** — We iterate over `n` strings. For each string of length `m`, sorting costs O(m log m). Dictionary operations (insert/lookup) are O(1) amortized per key of length m (with hashing cost O(m)), but the sort dominates.
- **Space: O(n * m)** — The dictionary stores all `n` strings, each up to length `m`. The sorted keys add at most O(n * m) additional space.

**When to use this approach**

- **Best when:** You want a clean, concise solution that is easy to write and debug. Sorting is a familiar primitive and the code is very short.
- **Avoid when:** The strings are very long and performance matters. The O(m log m) per-string sort cost adds up when `m` is large.

---

### Approach 2 — Character Count Key

**Intuition**

Instead of sorting, we can represent each string by its character frequency profile. Since the input contains only lowercase English letters, a fixed-size array of 26 counts uniquely identifies the character composition of a string. Two anagrams always produce the same count array. Converting this array to a tuple gives us a hashable dictionary key, bypassing the cost of sorting entirely.

**Algorithm**

1. Create a `defaultdict(list)` to group anagrams.
2. For each string `s` in the input:
   - Initialize a count array of 26 zeros (one slot per letter a-z).
   - Iterate through each character `c` in `s`, incrementing `count[ord(c) - ord('a')]`.
   - Convert the count array to a `tuple` (tuples are hashable, lists are not).
   - Append `s` to the list stored under that tuple key.
3. Return all the lists.

**Code**

```python
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_dict = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] += 1
            key = tuple(count)
            anagrams_dict[key].append(s)
        return list(anagrams_dict.values())
```

**Complexity**

- **Time: O(n * m)** — We iterate over `n` strings. For each string of length `m`, building the count array is O(m). Converting to a tuple is O(26) = O(1). Total is O(n * m).
- **Space: O(n * m)** — Same as above: the dictionary stores all strings. Each key is a 26-element tuple, which is O(1) per key, so keys contribute O(n) total.

**When to use this approach**

- **Best when:** You need optimal time complexity, especially when strings are long. The O(m) per-string cost beats O(m log m) sorting. Also ideal when the character set is fixed and small (like lowercase English letters).
- **Avoid when:** The character set is very large (e.g., full Unicode), which would make the count array impractically wide. In such cases, sorting or a `Counter`-based approach may be more practical.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Sorted Key | O(n * m log m) | O(n * m) | Short strings, concise code, quick implementation |
| Character Count Key | O(n * m) | O(n * m) | Long strings, optimal time, fixed small alphabet |

---

## Key Takeaway

Group Anagrams demonstrates the **canonical form** pattern: transform each input into a standard representation so that equivalent items map to the same key. Whether you sort the characters or build a frequency count, the core idea is the same — choose a representation that is identical for all anagrams and use it as a hash map key. The sorted approach is simpler to write; the character count approach is asymptotically faster. Recognizing when to use a canonical form to partition data into equivalence classes is a technique that recurs in many grouping and deduplication problems.

---

## Related Problems

- **[242. Valid Anagram](https://leetcode.com/problems/valid-anagram/)** — Determine if two strings are anagrams. Uses the same character-count or sorting technique on a single pair.
- **[438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/)** — Sliding window with a character count to find all anagram substrings.
- **[249. Group Shifted Strings](https://leetcode.com/problems/group-shifted-strings/)** — Same canonical-form grouping idea, but the equivalence relation is shift distance instead of character rearrangement.
- **[451. Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/)** — Uses character frequency counting as a building block for sorting.
- **[2273. Find Resultant Array After Removing Anagrams](https://leetcode.com/problems/find-resultant-array-after-removing-anagrams/)** — Remove consecutive anagrams using sorted or count-based comparison.
