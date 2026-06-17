# Counting Bits

**LeetCode #338** | Easy | Bit Manipulation, Dynamic Programming

## Problem Statement

Given an integer `n`, return an array `ans` of length `n + 1` such that for each `i` (`0 <= i <= n`), `ans[i]` is the **number of `1`s** in the binary representation of `i`.

**Constraints:**
- `0 <= n <= 10^5`

**Follow-up:** Can you solve it in `O(n)` time overall and `O(1)` extra space (excluding the output array)? Can you do it without using any built-in function like `__builtin_popcount`?

---

## Examples

### Example 1

**Input:** `n = 2`
**Output:** `[0, 1, 1]`

**Trace:**
- `i = 0`: binary `0` → 0 set bits
- `i = 1`: binary `1` → 1 set bit
- `i = 2`: binary `10` → 1 set bit
- Result: `[0, 1, 1]`

### Example 2

**Input:** `n = 5`
**Output:** `[0, 1, 1, 2, 1, 2]`

**Trace:**
- `i = 0`: `0`    → 0
- `i = 1`: `1`    → 1
- `i = 2`: `10`   → 1
- `i = 3`: `11`   → 2
- `i = 4`: `100`  → 1
- `i = 5`: `101`  → 2
- Result: `[0, 1, 1, 2, 1, 2]`

---

## Solutions

### Approach 1 — Pop Count per Number

**Intuition**

The most direct approach: for each number `i` from `0` to `n`, count its set bits independently. We can use the Brian Kernighan trick (`i & (i - 1)` clears the lowest set bit) or simply shift through all bits. Each number has at most `log(i)` bits, so counting takes `O(log i)` per number.

**Algorithm**

1. Create an output array of size `n + 1`.
2. For each `i` from `0` to `n`:
   - Count the number of `1` bits in `i` (e.g., using `n & (n - 1)` repeatedly).
   - Store the count in `ans[i]`.
3. Return `ans`.

**Code**

```python
class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = []
        for i in range(n + 1):
            count = 0
            num = i
            while num:
                num = num & (num - 1)
                count += 1
            ans.append(count)
        return ans
```

**Complexity**

- **Time: O(n * log n)** — Each number `i` takes `O(log i)` to count its bits; summed over all `i` from `0` to `n` this is `O(n log n)`.
- **Space: O(1)** extra — Beyond the output array, only a counter and temporary variable are used.

**When to use this approach**

- **Best when:** You want a simple, self-contained solution that doesn't require DP insight.
- **Avoid when:** The follow-up asks for `O(n)` time — this approach does redundant work across numbers.

---

### Approach 2 — DP with Last Set Bit (Right Shift)

**Intuition**

The number of set bits in `i` relates to `i >> 1` (i.e., `i` with its last bit removed). If we right-shift `i` by 1, we get a smaller number whose answer we already know. The only difference is whether the bit we shifted away was a `1` or `0`, which is simply `i & 1`. So `ans[i] = ans[i >> 1] + (i & 1)`.

**Algorithm**

1. Create an array `ans` of size `n + 1`, initialized to 0.
2. For each `i` from `1` to `n`:
   - `ans[i] = ans[i >> 1] + (i & 1)`
3. Return `ans`.

**Code**

```python
class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = [0] * (n + 1)
        for i in range(1, n + 1):
            ans[i] = ans[i >> 1] + (i & 1)
        return ans
```

**Complexity**

- **Time: O(n)** — Single pass from `1` to `n`, each step is `O(1)`.
- **Space: O(1)** extra — Only the output array is used.

**When to use this approach**

- **Best when:** You want the clearest DP recurrence. The relationship `i >> 1` is easy to visualize — just drop the last bit.
- **Avoid when:** You prefer the `i & (i - 1)` formulation (Approach 3), which connects to the Brian Kernighan trick.

---

### Approach 3 — DP with i & (i - 1)

**Intuition**

The expression `i & (i - 1)` clears the lowest set bit of `i`, producing a strictly smaller number. Since we process numbers in ascending order, `ans[i & (i - 1)]` is already computed. The current number `i` has exactly one more set bit than `i & (i - 1)`, so `ans[i] = ans[i & (i - 1)] + 1`.

**Algorithm**

1. Create an array `ans` of size `n + 1`, initialized to 0.
2. For each `i` from `1` to `n`:
   - `ans[i] = ans[i & (i - 1)] + 1`
3. Return `ans`.

**Code**

```python
class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = [0] * (n + 1)
        for i in range(1, n + 1):
            ans[i] = ans[i & (i - 1)] + 1
        return ans
```

**Complexity**

- **Time: O(n)** — Single pass from `1` to `n`, each step is `O(1)`.
- **Space: O(1)** extra — Only the output array is used.

**When to use this approach**

- **Best when:** You want to directly leverage the `n & (n - 1)` trick from "Number of 1 Bits" (LeetCode #191) and build on that knowledge.
- **Avoid when:** The right-shift recurrence (Approach 2) feels more intuitive to you — both are equally optimal.

---

## Approach Comparison

| Approach | Time | Space (extra) | Key Operation | Best For |
|---|---|---|---|---|
| Pop Count per Number | O(n log n) | O(1) | Kernighan per number | Simple baseline |
| DP with Right Shift | O(n) | O(1) | `ans[i >> 1] + (i & 1)` | Clearest DP recurrence |
| DP with i & (i - 1) | O(n) | O(1) | `ans[i & (i - 1)] + 1` | Builds on Kernighan trick |

---

## Key Takeaway

Bit manipulation recurrences turn repeated work into `O(1)` lookups. Both `i >> 1` and `i & (i - 1)` map `i` to a strictly smaller number whose answer is already computed, converting an `O(n log n)` brute-force into a clean `O(n)` DP. Recognizing these relationships — "dropping the last bit" or "clearing the lowest set bit" — is the key skill for bit-manipulation DP problems.

---

## Related Problems

- **[191. Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/)** — Count set bits for a single number; the `n & (n - 1)` trick used in Approach 3 comes directly from this problem.
- **[268. Missing Number](https://leetcode.com/problems/missing-number/)** — Another bit-manipulation problem using XOR properties.
- **[190. Reverse Bits](https://leetcode.com/problems/reverse-bits/)** — Companion bit-manipulation problem operating on 32-bit integers.
- **[1356. Sort Integers by The Number of 1 Bits](https://leetcode.com/problems/sort-integers-by-the-number-of-1-bits/)** — Sorting by popcount; this problem provides the popcount array.
