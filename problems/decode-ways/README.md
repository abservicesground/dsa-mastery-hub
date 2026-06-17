# Decode Ways

**LeetCode #91** | Medium | Dynamic Programming

## Problem Statement

A message containing letters from `A-Z` can be encoded into numbers using the following mapping:

```
'A' -> "1"
'B' -> "2"
...
'Z' -> "26"
```

To **decode** an encoded message, all the digits must be grouped then mapped back into letters using the reverse of the mapping above. There may be multiple ways to do so. For example, `"11106"` can be mapped into:
- `"AAJF"` with the grouping `(1 1 10 6)`
- `"KJF"` with the grouping `(11 10 6)`

Note that the grouping `(1 11 06)` is invalid because `"06"` cannot be mapped (only `"6"` is valid, not `"06"`).

Given a string `s` containing only digits, return the **number of ways** to decode it. The test cases are generated so that the answer fits in a 32-bit integer.

**Constraints:**
- `1 <= s.length <= 100`
- `s` contains only digits and may contain leading zeros.

---

## Examples

### Example 1

**Input:** `s = "12"`
**Output:** `2`

**Trace:**
- `"12"` can be decoded as:
  - `(1, 2)` -> `"AB"`
  - `(12)` -> `"L"`
- Two valid decodings.

### Example 2

**Input:** `s = "226"`
**Output:** `3`

**Trace:**
- `"226"` can be decoded as:
  - `(2, 2, 6)` -> `"BBF"`
  - `(22, 6)` -> `"VF"`
  - `(2, 26)` -> `"BZ"`
- Three valid decodings.

### Example 3

**Input:** `s = "06"`
**Output:** `0`

**Trace:**
- `"06"` cannot be decoded. `"0"` has no letter mapping, and `"06"` is not a valid two-digit code (leading zero).
- Zero valid decodings.

### Example 4

**Input:** `s = "10"`
**Output:** `1`

**Trace:**
- The only valid decoding is `(10)` -> `"J"`.
- `(1, 0)` is invalid because `"0"` does not map to any letter.
- One valid decoding.

---

## Solutions

### Approach 1 — Recursive with Memoization (Top-Down)

**Intuition**

At each position `i` in the string, we have at most two choices:
1. **Take one digit** `s[i]` — valid only if `s[i] != '0'` (there is no letter for `"0"`).
2. **Take two digits** `s[i:i+2]` — valid only if the two-digit number is between `10` and `26`.

This naturally forms a recursion tree. The number of decodings from position `i` onward is the sum of decodings from `i+1` (if a single digit is valid) and from `i+2` (if a two-digit code is valid). Since subproblems overlap heavily (position `i` may be reached from both `i-1` and `i-2`), we cache results to avoid redundant work.

**Algorithm**

1. Define `decode(i)` returning the number of decodings for `s[i:]`.
2. Base case: if `i == len(s)`, return `1` (successfully decoded the entire string).
3. If `s[i] == '0'`, return `0` (no valid decoding starts with `'0'`).
4. Count = `decode(i + 1)` (single digit).
5. If `i + 1 < len(s)` and `int(s[i:i+2]) <= 26`, add `decode(i + 2)` (two digits).
6. Cache and return the count.

**Code**

```python
class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {}

        def decode(i):
            if i == len(s):
                return 1
            if s[i] == '0':
                return 0
            if i in memo:
                return memo[i]

            count = decode(i + 1)

            if i + 1 < len(s) and int(s[i:i+2]) <= 26:
                count += decode(i + 2)

            memo[i] = count
            return count

        return decode(0)
```

**Complexity**

- **Time: O(n)** — Each position `0..n` is computed at most once; lookups are O(1).
- **Space: O(n)** — The memo dictionary holds up to `n+1` entries, and the recursion stack can be up to `n` frames deep.

**When to use this approach**

- **Best when:** You want to preserve the top-down recursive thinking and the decision tree is easy to reason about.
- **Avoid when:** You want to eliminate recursion overhead or reduce space usage.

---

### Approach 2 — Bottom-Up DP

**Intuition**

We can flip the recursion into an iterative approach. Define `dp[i]` as the number of ways to decode the substring `s[:i]` (the first `i` characters). We build this table from left to right:
- If the single digit `s[i-1]` is valid (not `'0'`), then `dp[i] += dp[i-1]`.
- If the two-digit number `s[i-2:i]` is valid (between `10` and `26`), then `dp[i] += dp[i-2]`.

The transitions mirror Fibonacci, but with validity constraints on which transitions are allowed.

**Algorithm**

1. Set `dp[0] = 1` (empty prefix has one way — the "do nothing" base case).
2. Set `dp[1] = 0` if `s[0] == '0'`, else `1`.
3. For `i` from `2` to `n`:
   - If `s[i-1] != '0'`, add `dp[i-1]` (single digit valid).
   - If `10 <= int(s[i-2:i]) <= 26`, add `dp[i-2]` (two digits valid).
4. Return `dp[n]`.

**Code**

```python
class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 0 if s[0] == '0' else 1

        for i in range(2, n + 1):
            if s[i - 1] != '0':
                dp[i] += dp[i - 1]

            two_digit = int(s[i - 2:i])
            if 10 <= two_digit <= 26:
                dp[i] += dp[i - 2]

        return dp[n]
```

**Complexity**

- **Time: O(n)** — Single pass through the string, constant work per character.
- **Space: O(n)** — The `dp` array has `n+1` entries.

**When to use this approach**

- **Best when:** You prefer iterative solutions and want a clear, tabular DP structure.
- **Avoid when:** Space is a concern and you want to optimize further.

---

### Approach 3 — Space-Optimized DP (Optimal)

**Intuition**

Just like Fibonacci and House Robber, the recurrence only depends on the two most recent values: `dp[i-1]` and `dp[i-2]`. We can replace the entire array with two variables, reducing space from O(n) to O(1).

**Algorithm**

1. Initialize `two_back = 1` (corresponds to `dp[0]`) and `one_back = 0 if s[0] == '0' else 1` (corresponds to `dp[1]`).
2. For each position `i` from `2` to `n`:
   - Set `current = 0`.
   - If `s[i-1] != '0'`, add `one_back` to `current`.
   - If `10 <= int(s[i-2:i]) <= 26`, add `two_back` to `current`.
   - Slide: `two_back = one_back`, `one_back = current`.
3. Return `one_back`.

**Code**

```python
class Solution:
    def numDecodings(self, s: str) -> int:
        two_back = 1
        one_back = 0 if s[0] == '0' else 1

        for i in range(2, len(s) + 1):
            current = 0
            if s[i - 1] != '0':
                current += one_back
            two_digit = int(s[i - 2:i])
            if 10 <= two_digit <= 26:
                current += two_back
            two_back = one_back
            one_back = current

        return one_back
```

**Complexity**

- **Time: O(n)** — Single pass through the string with constant work per character.
- **Space: O(1)** — Only two variables are maintained regardless of input size.

**When to use this approach**

- **Best when:** You want the optimal interview solution. Cleanest and most space-efficient.
- **Avoid when:** There is no reason to avoid this — it is optimal in both time and space.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Recursive with Memoization | O(n) | O(n) | Top-down thinking, clear decision tree |
| Bottom-Up DP | O(n) | O(n) | Iterative clarity, tabular structure |
| Space-Optimized DP | O(n) | O(1) | Optimal solution, interview default |

---

## Key Takeaway

Decode Ways is a **Fibonacci-like DP problem with validity constraints** on transitions. At each position you can take one digit or two digits, just like climbing 1 or 2 stairs — but not every step is valid (`'0'` blocks single-digit decoding, and two-digit codes must be `10-26`). The key skill is recognizing this constrained Fibonacci structure: the recurrence shape is the same, but each transition is gated by a validity check. Once you see the pattern, the space optimization to O(1) follows naturally.

---

## Related Problems

- **[70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)** — Pure Fibonacci DP without validity constraints; the structural template for this problem.
- **[639. Decode Ways II](https://leetcode.com/problems/decode-ways-ii/)** — Adds `'*'` as a wildcard digit, multiplying the number of valid decodings per transition.
- **[198. House Robber](https://leetcode.com/problems/house-robber/)** — Another two-state linear DP with a take-or-skip decision.
- **[2263. Number of Ways to Separate Numbers](https://leetcode.com/problems/make-array-non-decreasing-or-non-increasing/)** — More complex partitioning DP with constraints on splits.
- **[17. Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)** — Another digit-to-letter mapping problem, but using backtracking instead of DP.
