# 424. Longest Repeating Character Replacement

## Problem Statement

Given a string `s` consisting of uppercase English letters and an integer `k`, you may choose any character in the string and change it to any other uppercase English letter. You can perform this operation at most `k` times. Return the length of the longest substring containing the same letter you can get after performing the above operations.

**Constraints:**
- `1 <= s.length <= 10^5`
- `s` consists of only uppercase English letters
- `0 <= k <= s.length`

---

## Examples

### Example 1

```
Input:  s = "AABABBA", k = 1
Output: 4
```

**Trace:**

| Window        | Substring | Length | Most Frequent | Replacements Needed | Valid? |
|---------------|-----------|--------|---------------|---------------------|--------|
| [0, 0]        | A         | 1      | A (1)         | 1 - 1 = 0          | Yes    |
| [0, 1]        | AA        | 2      | A (2)         | 2 - 2 = 0          | Yes    |
| [0, 2]        | AAB       | 3      | A (2)         | 3 - 2 = 1          | Yes    |
| [0, 3]        | AABA      | 4      | A (3)         | 4 - 3 = 1          | Yes    |
| [0, 4]        | AABAB     | 5      | A (3)         | 5 - 3 = 2          | No     |
| shrink left   |           |        |               |                     |        |
| [1, 4]        | ABAB      | 4      | A (2)         | 4 - 2 = 2          | No     |
| [2, 4]        | BAB       | 3      | B (2)         | 3 - 2 = 1          | Yes    |
| [2, 5]        | BABB      | 4      | B (3)         | 4 - 3 = 1          | Yes    |
| [2, 6]        | BABBA     | 5      | B (3)         | 5 - 3 = 2          | No     |
| [3, 6]        | ABBA      | 4      | A/B (2)       | 4 - 2 = 2          | No     |
| [4, 6]        | BBA       | 3      | B (2)         | 3 - 2 = 1          | Yes    |

Longest valid window: length **4** (either "AABA" or "BABB").

### Example 2

```
Input:  s = "ABAB", k = 2
Output: 4
```

**Trace:**

| Window   | Substring | Length | Most Frequent | Replacements Needed | Valid? |
|----------|-----------|--------|---------------|---------------------|--------|
| [0, 0]   | A         | 1      | A (1)         | 1 - 1 = 0          | Yes    |
| [0, 1]   | AB        | 2      | A (1)         | 2 - 1 = 1          | Yes    |
| [0, 2]   | ABA       | 3      | A (2)         | 3 - 2 = 1          | Yes    |
| [0, 3]   | ABAB      | 4      | A (2)         | 4 - 2 = 2          | Yes    |

The entire string is valid with `k = 2` replacements. Answer: **4**.

---

## Solutions

### Approach 1 -- Sliding Window with max(counts) Recalculation

**Intuition**

A window `[l, r]` is valid when the number of characters that need to be replaced is at most `k`. The replacement count equals the window length minus the count of the most frequent character in the window: `(r - l + 1) - max(counts)`. If this exceeds `k`, shrink the window from the left until the condition is satisfied again.

**Algorithm**

1. Maintain a frequency array `counts` of size 26 (one slot per uppercase letter).
2. Expand `r` one position at a time, incrementing `counts[s[r]]`.
3. While `(r - l + 1) - max(counts) > k`, decrement `counts[s[l]]` and advance `l`.
4. After restoring validity, update `longest = max(longest, r - l + 1)`.
5. Return `longest`.

**Code**

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        l = 0
        counts = [0] * 26
        for r in range(len(s)):
            counts[ord(s[r]) - 65] += 1
            while (r - l + 1) - max(counts) > k:
                counts[ord(s[l]) - 65] -= 1
                l += 1
            longest = max(longest, r - l + 1)
        return longest
```

**Complexity**

- **Time: O(n)** -- The outer loop runs `n` times. The inner `while` loop shrinks the window, and each element is added and removed at most once, so `l` advances at most `n` times total. The `max(counts)` call scans a fixed-size array of 26 elements, costing O(26) = O(1) per invocation. Total: O(26n) = O(n).
- **Space: O(1)** -- The `counts` array has a fixed size of 26 regardless of input length.

**When to use this approach**

Use as the baseline solution that is easy to reason about. The `max(counts)` recalculation makes correctness obvious: every window validity check uses the exact current maximum frequency. Good for interviews when you want to establish a clear correct solution before optimizing.

---

### Approach 2 -- Sliding Window with Running max_count (Optimized)

**Intuition**

In Approach 1, `max(counts)` is recalculated on every validity check. We can instead maintain a running variable `max_count` that tracks the highest frequency any single character has ever reached within any window. The key insight: **we never decrement `max_count` when the window shrinks, and this is safe.**

Why not decrementing `max_count` is safe: the result `longest` can only improve when `max_count` increases, because a larger `max_count` means fewer replacements are needed. If the true maximum frequency in the current window has dropped below `max_count`, the window validity check `(r - l + 1) - max_count > k` becomes *more permissive* than reality -- the window might not actually be valid. But that is fine: the window will simply hold its current size (not grow) until a new character accumulates enough to raise `max_count` genuinely. The window never shrinks below the best length found so far, so no false answer is recorded. In effect, `max_count` acts as a high-water mark: the window can only grow when a character truly exceeds the previous best frequency, which is exactly when a longer valid window is possible.

**Algorithm**

1. Maintain a frequency array `counts` and a scalar `max_count = 0`.
2. Expand `r` one position at a time, incrementing `counts[s[r]]`.
3. Update `max_count = max(max_count, counts[s[r]])` (only increases).
4. If `(r - l + 1) - max_count > k`, decrement `counts[s[l]]` and advance `l` by 1 (shrink by exactly one -- an `if`, not a `while`).
5. Update `longest = max(longest, r - l + 1)`.
6. Return `longest`.

Note the shift from `while` to `if` in step 4: since `max_count` never decreases, the window shrinks by at most one per expansion step, maintaining the best-seen window size as a floor.

**Code**

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        l = 0
        max_count = 0
        counts = [0] * 26
        for r in range(len(s)):
            counts[ord(s[r]) - 65] += 1
            max_count = max(max_count, counts[ord(s[r]) - 65])
            if (r - l + 1) - max_count > k:
                counts[ord(s[l]) - 65] -= 1
                l += 1
            longest = max(longest, r - l + 1)
        return longest
```

**Complexity**

- **Time: O(n)** -- Single pass. Each iteration does O(1) work: one array update, one comparison for `max_count`, one validity check, and at most one left-pointer advance. No inner loop or fixed-size scan. Strictly O(n) with a smaller constant than Approach 1.
- **Space: O(1)** -- Same fixed-size `counts` array of 26 elements plus one scalar `max_count`.

**When to use this approach**

Use as the optimal solution in interviews and production. It eliminates the O(26) per-step overhead of `max(counts)` and replaces the `while` loop with a single `if`. The subtle correctness argument (stale `max_count` only prevents growth, never causes a wrong answer) is a strong interview talking point that demonstrates deep understanding of sliding window invariants.

---

## Approach Comparison

| Approach                             | Time | Space | Strengths                                                         | Weaknesses                                                      |
|--------------------------------------|------|-------|-------------------------------------------------------------------|-----------------------------------------------------------------|
| Sliding Window + max(counts)         | O(n) | O(1)  | Simple correctness argument; exact max frequency each step        | O(26) scan per validity check; uses `while` loop to shrink      |
| Sliding Window + Running max_count   | O(n) | O(1)  | Smaller constant; `if` replaces `while`; no redundant scanning    | Stale `max_count` requires subtle correctness reasoning          |

---

## Key Takeaway

The core pattern is **sliding window with a frequency constraint**: a window is valid when `window_length - max_frequency <= k`. The optimization of tracking a high-water-mark `max_count` instead of recalculating `max(counts)` each step is a recurring technique in sliding window problems. The insight that a stale (too-large) `max_count` can only prevent the window from growing -- never cause it to report a wrong answer -- is transferable to any problem where you track a running extreme to gate window expansion.

---

## Related Problems

- **3. Longest Substring Without Repeating Characters** -- Sliding window with a distinctness constraint instead of a replacement budget.
- **76. Minimum Window Substring** -- Sliding window that shrinks to find the minimum valid window rather than expanding to find the maximum.
- **239. Sliding Window Maximum** -- Maintaining a running maximum over a sliding window using a monotonic deque.
- **1004. Max Consecutive Ones III** -- Nearly identical structure: flip at most `k` zeros to find the longest run of ones. This is the binary-alphabet special case of problem 424.
- **2024. Maximize the Confusion of an Exam** -- Same sliding window + replacement budget pattern applied to a binary string of T/F answers.
