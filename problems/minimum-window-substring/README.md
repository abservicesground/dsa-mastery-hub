# Minimum Window Substring

**LeetCode #76** | Hard | Hash Table, String, Sliding Window

## Problem Statement

Given two strings `s` and `t`, return the minimum window substring of `s` such that every character in `t` (including duplicates) is included in the window. If no such window exists, return the empty string `""`.

The answer is guaranteed to be unique when it exists.

**Constraints:**
- `1 <= s.length, t.length <= 10^5`
- `s` and `t` consist of uppercase and lowercase English letters.

**Follow-up:** Could you find an algorithm that runs in O(m + n) time?

---

## Examples

### Example 1

**Input:** `s = "ADOBECODEBANC"`, `t = "ABC"`
**Output:** `"BANC"`

**Trace:**
```
    s = "ADOBECODEBANC",  t = "ABC"
    Need: A:1, B:1, C:1  (3 characters to satisfy)

    Expand right pointer:
      [A]DOBECODEBANC    have A:1  -> formed 1/3
      [AD]OBECODEBANC    have A:1, D:1 -> 1/3
      [ADO]BECODEBANC    have A:1, D:1, O:1 -> 1/3
      [ADOB]ECODEBANC    have A:1, B:1 -> 2/3
      [ADOBE]CODEBANC    have A:1, B:1 -> 2/3
      [ADOBEC]ODEBANC    have A:1, B:1, C:1 -> 3/3 -- valid window!

    Contract left pointer:
      A[DOBEC]ODEBANC    lost A -> 2/3, stop contracting
      Record window "ADOBEC" (length 6)

    Continue expanding:
      A[DOBECO]DEBANC    2/3
      A[DOBEcod]EBANC   2/3  (lowercase letters not in t)
      A[DOBECODE]BANC    2/3
      A[DOBECODEB]ANC    have B:2 >= B:1 -> still 2/3 (extra B)
      A[DOBECODEБА]NC    have A:1 -> 3/3, valid!

    Contract:
      ...eventually find "BANC" (length 4) as the minimum.

    Result: "BANC"
```

### Example 2

**Input:** `s = "a"`, `t = "a"`
**Output:** `"a"`

**Trace:**
```
    s = "a",  t = "a"
    Need: a:1

    Expand: [a] -> have a:1 -> 1/1, valid window.
    Window is "a" (length 1). Cannot contract further.

    Result: "a"
```

### Example 3

**Input:** `s = "a"`, `t = "aa"`
**Output:** `""`

**Trace:**
```
    s = "a",  t = "aa"
    Need: a:2

    Expand: [a] -> have a:1, need a:2 -> 1/2, never valid.
    No valid window exists.

    Result: ""
```

---

## Solutions

### Approach 1 -- Sliding Window with Two Counters

**Intuition**

Use two hash maps: one (`need`) counting the required frequency of each character in `t`, and another (`window`) counting the current frequency of each character in the sliding window. Maintain a `formed` counter that tracks how many distinct characters in `t` have been fully satisfied (i.e., window count >= required count). Expand the window by moving the right pointer; once all characters are satisfied, contract from the left to find the smallest valid window.

**Algorithm**

1. Build `need` -- a frequency map of characters in `t`.
2. Initialize `window` as an empty counter, `formed = 0`, `required = len(need)`.
3. Use two pointers `left = 0` and `right` scanning across `s`:
   - Add `s[right]` to `window`. If `window[s[right]] == need[s[right]]`, increment `formed`.
   - While `formed == required` (window is valid):
     - Update the answer if the current window is smaller than the best.
     - Remove `s[left]` from the window. If its count drops below `need[s[left]]`, decrement `formed`.
     - Move `left` forward.
4. Return the best window found, or `""` if none.

**Code**

```python
from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need = Counter(t)
        window = {}
        required = len(need)  # number of distinct chars in t to satisfy
        formed = 0            # how many distinct chars currently satisfied

        best_len = float('inf')
        best_left = 0
        left = 0

        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1

            # Check if this character's requirement is now fully met
            if char in need and window[char] == need[char]:
                formed += 1

            # Contract the window from the left while it remains valid
            while formed == required:
                window_size = right - left + 1
                if window_size < best_len:
                    best_len = window_size
                    best_left = left

                leaving = s[left]
                window[leaving] -= 1
                if leaving in need and window[leaving] < need[leaving]:
                    formed -= 1
                left += 1

        return "" if best_len == float('inf') else s[best_left:best_left + best_len]
```

**Complexity**

- **Time: O(m + n)** -- where m = len(s) and n = len(t). Building the `need` map is O(n). Each character in `s` is visited at most twice (once by `right`, once by `left`), so the sliding window is O(m). Total: O(m + n).
- **Space: O(m + n)** -- `need` stores at most n entries (though bounded by alphabet size), `window` stores at most m distinct characters. In practice both are bounded by the alphabet size (52 for English letters), so effectively O(1) extra space.

**When to use this approach**

- **Best when:** This is the standard approach and the expected interview answer. It is clean, efficient, and handles all cases uniformly.
- **Avoid when:** There is no real downside. This is the recommended solution.

---

### Approach 2 -- Sliding Window with Filtered Index List

**Intuition**

When `t` is much shorter than `s` and many characters in `s` are not in `t`, most of the window expansion and contraction touches irrelevant characters. Optimize by pre-filtering: build a list of `(index, char)` pairs for only the positions in `s` that contain characters present in `t`. Run the sliding window over this filtered list instead of the full string. This makes the inner loop proportional to the number of relevant characters rather than the length of `s`.

**Algorithm**

1. Build `need` -- a frequency map of characters in `t`.
2. Build `filtered` -- a list of `(index, char)` for each position in `s` where `s[i]` is in `need`.
3. Run the same two-counter sliding window over `filtered`:
   - `right` iterates through `filtered`. Add the character to `window`.
   - When `formed == required`, contract from `left` through `filtered`.
   - Compute the actual window length using the original indices: `filtered[right][0] - filtered[left][0] + 1`.
4. Return the best window.

**Code**

```python
from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need = Counter(t)
        required = len(need)

        # Keep only positions in s that have characters relevant to t
        filtered = [(i, ch) for i, ch in enumerate(s) if ch in need]

        window = {}
        formed = 0
        best_len = float('inf')
        best_left = 0
        left = 0  # pointer into the filtered list

        for right in range(len(filtered)):
            char = filtered[right][1]
            window[char] = window.get(char, 0) + 1

            if window[char] == need[char]:
                formed += 1

            # Contract using the filtered list
            while formed == required:
                # Actual window spans from filtered[left][0] to filtered[right][0]
                start_idx = filtered[left][0]
                end_idx = filtered[right][0]
                window_size = end_idx - start_idx + 1

                if window_size < best_len:
                    best_len = window_size
                    best_left = start_idx

                leaving = filtered[left][1]
                window[leaving] -= 1
                if window[leaving] < need[leaving]:
                    formed -= 1
                left += 1

        return "" if best_len == float('inf') else s[best_left:best_left + best_len]
```

**Complexity**

- **Time: O(m + n)** -- Building `filtered` is O(m). The sliding window iterates over `filtered` which has at most m entries, with each entry visited at most twice. Worst case is the same as Approach 1, but in practice it is faster when `t` is sparse relative to `s`.
- **Space: O(m + n)** -- The `filtered` list can hold up to m entries. The counter maps are bounded by alphabet size.

**When to use this approach**

- **Best when:** `t` is small and `s` is very long with many characters not in `t`. The filtered list skips irrelevant positions, reducing the constant factor of the inner loop.
- **Avoid when:** Most characters in `s` appear in `t`, which makes the filtered list nearly as long as `s` itself. The extra memory for the filtered list adds overhead with no benefit.

---

## Approach Comparison

| Approach | Time | Space | Inner Loop Over | Best For |
|---|---|---|---|---|
| Two Counters (Standard) | O(m + n) | O(m + n) | Every character in s | General-purpose, clean code |
| Filtered Index List | O(m + n) | O(m + n) | Only relevant characters | Sparse t relative to s |

---

## Key Takeaway

Minimum Window Substring is the canonical problem for the **expand/contract sliding window template**: expand the right pointer to include more elements until a condition is met, then contract the left pointer to find the smallest valid window, recording the best answer along the way. The `formed` vs `required` counter pattern -- tracking how many distinct requirements are fully satisfied rather than checking the entire frequency map on each step -- is what makes the solution O(m + n) instead of O(m * n). This same template applies to a wide family of "find the smallest/largest window satisfying some constraint" problems.

---

## Related Problems

- **[3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)** -- Sliding window finding the longest valid window instead of the shortest.
- **[209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)** -- Minimum window where the sum meets a target, same expand/contract pattern.
- **[438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/)** -- Fixed-size sliding window checking character frequency match.
- **[567. Permutation in String](https://leetcode.com/problems/permutation-in-string/)** -- Fixed-size window checking if one string's permutation exists in another.
- **[30. Substring with Concatenation of All Words](https://leetcode.com/problems/substring-with-concatenation-of-all-words/)** -- Harder sliding window variant with word-level matching.
