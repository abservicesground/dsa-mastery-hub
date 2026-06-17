# Maximum Product Subarray

**LeetCode #152** | Medium | Dynamic Programming

## Problem Statement

Given an integer array `nums`, find a **contiguous non-empty subarray** within the array that has the largest product, and return the product.

The test cases are generated so that the answer will fit in a **32-bit** integer.

A **subarray** is a contiguous subsequence of the array.

**Constraints:**
- `1 <= nums.length <= 2 * 10^4`
- `-10 <= nums[i] <= 10`
- The product of any subarray of `nums` is guaranteed to fit in a 32-bit integer.

---

## Examples

### Example 1

**Input:** `nums = [2, 3, -2, 4]`
**Output:** `6`

**Trace:**
- Subarray `[2, 3]` has the largest product: `2 * 3 = 6`.
- Including `-2` would give `6 * -2 = -12`, which is worse.
- Starting fresh at `4` gives only `4`.
- Best product: **6**.

### Example 2

**Input:** `nums = [-2, 0, -1]`
**Output:** `0`

**Trace:**
- `-2` alone gives `-2`. The subarray `[-2, 0]` gives `0`. Subarray `[0]` gives `0`. Subarray `[0, -1]` gives `0`. Subarray `[-1]` gives `-1`.
- Best product: **0**.

### Example 3

**Input:** `nums = [-2, 3, -4]`
**Output:** `24`

**Trace:**
- The entire array: `-2 * 3 * -4 = 24`. Two negatives cancel out.
- This is why tracking the minimum (most negative) product matters — it can become the maximum when multiplied by another negative.
- Best product: **24**.

---

## Solutions

### Approach 1 — Brute Force

**Intuition**

The most straightforward approach: enumerate every possible subarray, compute its product, and keep the largest. For each starting index `i`, extend the subarray one element at a time to every ending index `j >= i`, maintaining a running product as we go.

**Algorithm**

1. Initialize `max_product` to the first element (guarantees a valid subarray).
2. For each starting index `i` from `0` to `n-1`:
   - Set `current_product = 1`.
   - For each ending index `j` from `i` to `n-1`:
     - Multiply `current_product` by `nums[j]`.
     - Update `max_product = max(max_product, current_product)`.
3. Return `max_product`.

**Code**

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_product = nums[0]
        for i in range(len(nums)):
            current_product = 1
            for j in range(i, len(nums)):
                current_product *= nums[j]
                max_product = max(max_product, current_product)
        return max_product
```

**Complexity**

- **Time: O(n^2)** — Two nested loops, each up to `n` iterations.
- **Space: O(1)** — Only a few scalar variables are used.

**When to use this approach**

- **Best when:** You need a quick, correct baseline or the array is small enough that O(n^2) is acceptable.
- **Avoid when:** The array can have up to 20,000 elements — the quadratic runtime will be too slow.

---

### Approach 2 — Track Min/Max DP (Optimal)

**Intuition**

Unlike Maximum Subarray (where we only track the current max), products have a twist: **a very negative number can become the largest product** if it is multiplied by another negative number. So at each position, we must track both the `current_max` (largest product ending here) and `current_min` (smallest/most-negative product ending here). When we encounter a negative number, the min and max swap roles — the old minimum times the negative becomes the new maximum candidate.

At each element `nums[i]`, the product ending here is one of three things:
- `nums[i]` alone (start a new subarray),
- `current_max * nums[i]` (extend the best positive run), or
- `current_min * nums[i]` (a negative times a negative becomes positive).

**Algorithm**

1. Initialize `current_max = current_min = global_max = nums[0]`.
2. For each element from index `1` to `n-1`:
   - Compute three candidates: `nums[i]`, `current_max * nums[i]`, `current_min * nums[i]`.
   - Set `current_max` to the maximum of the three candidates.
   - Set `current_min` to the minimum of the three candidates.
   - Update `global_max = max(global_max, current_max)`.
3. Return `global_max`.

**Code**

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        current_max = current_min = global_max = nums[0]
        for i in range(1, len(nums)):
            # All three candidates for the product ending at index i
            candidates = (nums[i], current_max * nums[i], current_min * nums[i])
            current_max = max(candidates)
            current_min = min(candidates)
            global_max = max(global_max, current_max)
        return global_max
```

**Complexity**

- **Time: O(n)** — A single pass through the array with constant work per element.
- **Space: O(1)** — Only three scalar variables are maintained.

**When to use this approach**

- **Best when:** You want the optimal interview solution. This handles all edge cases (zeros, negatives, single elements) cleanly.
- **Avoid when:** There is no reason to avoid this — it is optimal in both time and space.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Brute Force | O(n^2) | O(1) | Quick baseline, small inputs |
| Track Min/Max DP | O(n) | O(1) | Optimal solution, interview default |

---

## Key Takeaway

The critical insight for Maximum Product Subarray is that **negatives can flip signs**, so tracking only the running maximum (as in Kadane's algorithm for sums) is not enough. By maintaining both `current_max` and `current_min` at every position, we capture the possibility that a large negative product can become the global maximum when multiplied by another negative. This "track both extremes" pattern is essential whenever the operation (here, multiplication) can invert the ordering.

---

## Related Problems

- **[53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)** — Same subarray structure but with addition; only needs a single running max (Kadane's algorithm).
- **[198. House Robber](https://leetcode.com/problems/house-robber/)** — Linear DP with a "take or skip" decision at each position.
- **[238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)** — Product-based array problem using prefix and suffix products.
- **[628. Maximum Product of Three Numbers](https://leetcode.com/problems/maximum-product-of-three-numbers/)** — Selecting elements (not contiguous) where negative handling is also key.
- **[1567. Maximum Length of Subarray With Positive Product](https://leetcode.com/problems/maximum-length-of-subarray-with-positive-product/)** — Tracks sign parity of subarrays using a similar min/max tracking idea.
