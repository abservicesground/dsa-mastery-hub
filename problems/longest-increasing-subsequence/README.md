# Longest Increasing Subsequence

**LeetCode #300** | Medium | Dynamic Programming, Binary Search

## Problem Statement

Given an integer array `nums`, return the length of the **longest strictly increasing subsequence**. A subsequence is a sequence derived from the array by deleting some (or no) elements without changing the order of the remaining elements.

**Constraints:**
- `1 <= nums.length <= 2500`
- `-10^4 <= nums[i] <= 10^4`

**Follow-up:** Can you come up with an algorithm that runs in O(n log n) time complexity?

---

## Examples

### Example 1

**Input:** `nums = [10, 9, 2, 5, 3, 7, 101, 18]`
**Output:** `4`

**Trace:**
- Build `dp` where `dp[i]` = length of LIS ending at index `i`.
- `dp[0] = 1` — subsequence [10].
- `dp[1] = 1` — 9 < 10, cannot extend any previous LIS; subsequence [9].
- `dp[2] = 1` — 2 < 10, 2 < 9; subsequence [2].
- `dp[3] = 2` — 5 > 2, so extend dp[2]; subsequence [2, 5].
- `dp[4] = 2` — 3 > 2, so extend dp[2]; subsequence [2, 3].
- `dp[5] = 3` — 7 > 2, 7 > 5, 7 > 3; best extension is dp[3]+1 or dp[4]+1 = 3; subsequence [2, 5, 7] or [2, 3, 7].
- `dp[6] = 4` — 101 > everything before; best extension is dp[5]+1 = 4; subsequence [2, 5, 7, 101].
- `dp[7] = 4` — 18 > 7, so extend dp[5]+1 = 4; subsequence [2, 5, 7, 18].
- `dp = [1, 1, 1, 2, 2, 3, 4, 4]`. Maximum is 4.
- Answer: 4. One valid LIS is [2, 3, 7, 101].

### Example 2

**Input:** `nums = [0, 1, 0, 3, 2, 3]`
**Output:** `4`

**Trace:**
- `dp[0] = 1` — [0].
- `dp[1] = 2` — 1 > 0, extend dp[0]; [0, 1].
- `dp[2] = 1` — 0 is not greater than 0 or 1; [0].
- `dp[3] = 3` — 3 > 0 (dp[0]+1=2), 3 > 1 (dp[1]+1=3), 3 > 0 (dp[2]+1=2); best is 3; [0, 1, 3].
- `dp[4] = 3` — 2 > 0 (dp[0]+1=2), 2 > 1 (dp[1]+1=3); best is 3; [0, 1, 2].
- `dp[5] = 4` — 3 > 2 (dp[4]+1=4); best is 4; [0, 1, 2, 3].
- `dp = [1, 2, 1, 3, 3, 4]`. Maximum is 4.
- Answer: 4. One valid LIS is [0, 1, 2, 3].

### Example 3

**Input:** `nums = [7, 7, 7, 7, 7]`
**Output:** `1`

**Trace:**
- The subsequence must be **strictly** increasing. No element is greater than any other, so every LIS has length 1.
- Answer: 1.

---

## Solutions

### Approach 1 -- Bottom-Up Dynamic Programming

**Intuition**

Define `dp[i]` as the length of the longest increasing subsequence that **ends at index i**. To compute `dp[i]`, look at every earlier index `j < i`: if `nums[j] < nums[i]`, we can extend the LIS ending at `j` by appending `nums[i]`, giving `dp[j] + 1`. We take the maximum over all such `j`. If no earlier element is smaller, `dp[i] = 1` (the element by itself). The final answer is the maximum value in the entire `dp` array.

**Algorithm**

1. Create array `dp` of length `n`, initialized to 1 (every element is a subsequence of length 1).
2. For each `i` from 1 to `n - 1`:
   - For each `j` from 0 to `i - 1`:
     - If `nums[j] < nums[i]`, set `dp[i] = max(dp[i], dp[j] + 1)`.
3. Return `max(dp)`.

**Code**

```python
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1] * n
        for i in range(1, n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)
```

**Complexity**

- **Time: O(n^2)** -- Two nested loops, each up to `n` iterations. For `n = 2500`, this is about 3.1 million operations, which is comfortable.
- **Space: O(n)** -- The `dp` array has `n` entries.

**When to use this approach**

- **Best when:** The array is small to moderate (n <= ~2500), you want simple and readable code, or you need to reconstruct the actual subsequence (by backtracking through `dp`).
- **Avoid when:** `n` is large (e.g., 10^5 or more) and time limits are tight. The quadratic runtime becomes a bottleneck.

---

### Approach 2 -- Patience Sorting / Binary Search

**Intuition**

Imagine playing a card game (patience solitaire). You process elements left to right and maintain a list `tails` where `tails[k]` is the **smallest possible tail element** of any increasing subsequence of length `k + 1` found so far. This list is always sorted in increasing order. For each new element:
- If it is larger than every element in `tails`, it extends the longest subsequence -- append it.
- Otherwise, find the leftmost position in `tails` where the value is >= the current element, and replace that value. This does not change any subsequence length, but it lowers the tail value, keeping future extensions as flexible as possible.

The length of `tails` at the end equals the length of the LIS. We use binary search (`bisect_left`) to find the replacement position in O(log n).

**Algorithm**

1. Initialize an empty list `tails`.
2. For each `num` in `nums`:
   - Binary search for the leftmost index `pos` in `tails` where `tails[pos] >= num`.
   - If `pos == len(tails)`, append `num` (new longest subsequence found).
   - Otherwise, set `tails[pos] = num` (lower the tail to keep options open).
3. Return `len(tails)`.

**Code**

```python
import bisect

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        tails = []
        for num in nums:
            pos = bisect.bisect_left(tails, num)
            if pos == len(tails):
                tails.append(num)
            else:
                tails[pos] = num
        return len(tails)
```

**Complexity**

- **Time: O(n log n)** -- Each of the `n` elements requires one binary search over `tails`, which has at most `n` entries: O(log n) per element.
- **Space: O(n)** -- The `tails` array stores at most `n` elements.

**When to use this approach**

- **Best when:** `n` is large and you need optimal performance, or the problem only asks for the LIS length (not the actual subsequence). This is the standard O(n log n) answer to the follow-up question.
- **Avoid when:** You need to reconstruct the actual LIS elements -- `tails` does not store a valid subsequence itself (it stores smallest-tail candidates). Reconstruction requires additional bookkeeping.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Bottom-Up DP | O(n^2) | O(n) | Simplicity, subsequence reconstruction, small n |
| Patience Sorting / Binary Search | O(n log n) | O(n) | Large n, optimal performance, interview follow-up |

---

## Key Takeaway

LIS is the prototypical **subsequence DP** problem. The O(n^2) DP solution defines `dp[i]` as the answer ending at index `i` and checks all previous indices -- a pattern that recurs in many subsequence problems. The O(n log n) patience sorting approach is a separate insight: maintaining a sorted array of smallest tail values and using binary search to update it. Recognizing that `tails` stays sorted is the key to the speedup. In interviews, start with the DP solution (clear and correct), then optimize to the binary search approach when prompted by the O(n log n) follow-up.

---

## Related Problems

- **[674. Longest Continuous Increasing Subsequence](https://leetcode.com/problems/longest-continuous-increasing-subsequence/)** -- Simpler variant requiring *contiguous* elements; solvable in O(n) with a single pass.
- **[673. Number of Longest Increasing Subsequences](https://leetcode.com/problems/number-of-longest-increasing-subsequences/)** -- Extends this problem to *count* how many LIS exist; requires tracking both length and count in the DP.
- **[354. Russian Doll Envelopes](https://leetcode.com/problems/russian-doll-envelopes/)** -- 2D extension: sort by one dimension, then find LIS on the other using the O(n log n) approach.
- **[646. Maximum Length of Pair Chain](https://leetcode.com/problems/maximum-length-of-pair-chain/)** -- Similar greedy/DP structure with interval pairs instead of single values.
- **[1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/)** -- Related subsequence DP; LIS can be reduced to LCS by sorting the array and finding LCS with the original.
