# Longest Substring Without Repeating Characters

**LeetCode #3** | Medium | Hash Table, String, Sliding Window

## Problem Statement

Given a string `s`, find the length of the **longest substring** that contains no repeating characters. A substring is a contiguous sequence of characters within the string.

**Constraints:**
- `0 <= s.length <= 5 * 10^4`
- `s` consists of English letters, digits, symbols, and spaces.

---

## Examples

### Example 1

**Input:** `s = "abcabcbb"`
**Output:** `3`

**Trace:**
- Start with window `""`, left = 0.
- Expand right: `"a"`, `"ab"`, `"abc"` — all unique, longest = 3.
- Right hits `'a'` at index 3: `'a'` already in window. Shrink left past the previous `'a'` (left moves to 1). Window becomes `"bca"`, longest still 3.
- Right hits `'b'` at index 4: `'b'` already in window. Shrink left past the previous `'b'` (left moves to 2). Window becomes `"cab"`, longest still 3.
- Right hits `'c'` at index 5: `'c'` already in window. Shrink left to 3. Window becomes `"abc"`, longest still 3.
- Right hits `'b'` at index 6: `'b'` already in window. Shrink left to 5. Window becomes `"cb"`.
- Right hits `'b'` at index 7: `'b'` already in window. Shrink left to 7. Window becomes `"b"`.
- Final answer: **3** (substring `"abc"`).

### Example 2

**Input:** `s = "bbbbb"`
**Output:** `1`

**Trace:**
- Expand right to `'b'` at index 0: window `"b"`, longest = 1.
- Right hits `'b'` at index 1: duplicate. Shrink left to 1. Window `"b"`, longest still 1.
- This repeats for every character. The longest unique substring is always a single `'b'`.
- Final answer: **1**.

### Example 3

**Input:** `s = "pwwkew"`
**Output:** `3`

**Trace:**
- Expand: `"p"`, `"pw"` — longest = 2.
- Right hits `'w'` at index 2: `'w'` already in window. Shrink left past previous `'w'` (left moves to 2). Window `"w"`, longest still 2.
- Expand: `"wk"`, `"wke"`, `"wkew"` — but `'w'` repeats at index 5. Shrink left to 3. Window `"kew"`, longest = 3.
- Final answer: **3** (substring `"wke"` or `"kew"`).

---

## Solutions

### Approach 1 — Brute Force

**Intuition**

The most straightforward approach is to examine every possible substring and check whether it contains all unique characters. For each starting index `i`, extend the substring one character at a time to index `j`. If the new character already appears in the current substring, stop extending from that start and move to the next one. Track the longest valid substring seen.

**Algorithm**

1. For each starting index `i` from `0` to `n - 1`:
   - For each ending index `j` from `i` to `n - 1`:
     - If `s[j]` already appears in `s[i:j]`, break (any longer substring from `i` will also contain the duplicate).
     - Otherwise, update `max_length = max(max_length, j - i + 1)`.
2. Return `max_length`.

**Code**

```python
def length_of_longest_substring(s):
    max_length = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            if s[j] in s[i:j]:  # check if character already in current window
                break
            max_length = max(max_length, j - i + 1)
    return max_length
```

**Complexity**

- **Time: O(n^3)** — Two nested loops give O(n^2) substrings. For each, the `in` check on the slice `s[i:j]` takes up to O(n), making the total O(n^3).
- **Space: O(n)** — The slice `s[i:j]` creates a new string of up to length n.

**When to use this approach**

- **Best when:** You need a quick, obviously correct reference implementation to validate against, or the input is extremely short (n < 50).
- **Avoid when:** The input has any meaningful size. Cubic time is far too slow for n up to 50,000.

---

### Approach 2 — Sliding Window with Set

**Intuition**

Instead of rechecking entire substrings from scratch, maintain a sliding window `[left, right]` over the string. Use a set to track which characters are currently in the window. When the right pointer encounters a character already in the set, shrink the window from the left — removing characters from the set one by one — until the duplicate is gone. This ensures every character enters and leaves the set at most once, giving linear time.

**Algorithm**

1. Initialize `left = 0`, `longest = 0`, and an empty set `char_set`.
2. Iterate `right` from `0` to `n - 1`:
   - While `s[right]` is in `char_set`, remove `s[left]` from the set and increment `left`. This shrinks the window until the duplicate is removed.
   - Add `s[right]` to `char_set`.
   - Update `longest = max(longest, right - left + 1)`.
3. Return `longest`.

**Code**

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0
        char_set = set()

        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])  # shrink window from left
                left += 1
            char_set.add(s[right])
            window_size = right - left + 1
            longest = max(longest, window_size)

        return longest
```

**Complexity**

- **Time: O(n)** — Each character is added to and removed from the set at most once. The left pointer only moves forward, so the inner while loop runs at most n times across the entire outer loop. Total work is at most 2n.
- **Space: O(min(n, m))** — where m is the size of the character set. The set holds at most min(n, m) entries. For the given constraints (ASCII characters), m = 128, so space is effectively O(1).

**When to use this approach**

- **Best when:** You want a clean, easy-to-understand optimal solution. This is the standard sliding window pattern and the most common interview answer.
- **Avoid when:** The input contains many repeated characters clustered together (e.g., `"aab...b"`), where the left pointer might need to walk through many characters. The hash map approach below can skip directly past the duplicate.

---

### Approach 3 — Sliding Window with Hash Map (Optimized Jump)

**Intuition**

The set-based approach sometimes moves the left pointer one step at a time through several characters before clearing the duplicate. We can do better by storing each character's most recent index in a hash map. When a duplicate is found, jump the left pointer directly past the previous occurrence — no incremental removal needed. This is still O(n) but performs fewer operations per duplicate encounter.

**Algorithm**

1. Initialize `left = 0`, `longest = 0`, and an empty hash map `char_index` mapping characters to their latest index.
2. Iterate `right` from `0` to `n - 1`:
   - If `s[right]` is in `char_index` **and** `char_index[s[right]] >= left` (meaning the previous occurrence is inside the current window), jump `left` to `char_index[s[right]] + 1`.
   - Update `char_index[s[right]] = right`.
   - Update `longest = max(longest, right - left + 1)`.
3. Return `longest`.

**Code**

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0
        char_index = {}  # character -> most recent index

        for right in range(len(s)):
            if s[right] in char_index and char_index[s[right]] >= left:
                # Jump left pointer past the previous occurrence
                left = char_index[s[right]] + 1

            char_index[s[right]] = right  # update latest index for this char
            longest = max(longest, right - left + 1)

        return longest
```

**Complexity**

- **Time: O(n)** — Single pass through the string. Each iteration does O(1) hash map operations. Unlike the set approach, the left pointer jumps directly instead of walking, so there is no inner loop.
- **Space: O(min(n, m))** — where m is the character set size. The hash map stores at most one entry per distinct character. For ASCII, m = 128.

**When to use this approach**

- **Best when:** You want the most efficient solution in practice, especially when the input has many duplicates. The direct jump avoids unnecessary incremental removals.
- **Avoid when:** The simpler set-based version is sufficient and easier to explain. Both are O(n), so the difference matters most in tight performance scenarios or very large inputs.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Brute Force | O(n^3) | O(n) | Correctness reference, tiny inputs |
| Sliding Window (Set) | O(n) | O(min(n, m)) | Clean interview answer, general case |
| Sliding Window (Hash Map) | O(n) | O(min(n, m)) | Best constant factors, many duplicates |

---

## Key Takeaway

This problem is the textbook introduction to the **sliding window** pattern. The core insight is that when a constraint is violated (a duplicate character appears), you don't restart from scratch — you shrink the window from the left just enough to restore the invariant, then keep expanding. The jump from O(n^3) brute force to O(n) sliding window comes from recognizing that the left and right pointers each traverse the string at most once. The hash map refinement shows that within the sliding window framework, you can often optimize how much the left pointer moves by remembering more information about past positions.

---

## Related Problems

- **[76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)** — Sliding window that shrinks to find the smallest valid window instead of the largest.
- **[159. Longest Substring with At Most Two Distinct Characters](https://leetcode.com/problems/longest-substring-with-at-most-two-distinct-characters/)** — Same sliding window pattern with a relaxed uniqueness constraint.
- **[340. Longest Substring with At Most K Distinct Characters](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/)** — Generalizes the "at most K distinct" variant.
- **[424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)** — Sliding window with a different validity condition (allowed replacements).
- **[992. Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/)** — Applies the sliding window to counting subarrays rather than finding the longest.
