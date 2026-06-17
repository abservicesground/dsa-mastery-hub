# 238. Product of Array Except Self

## Problem Statement

Given an integer array `nums`, return an array `answer` where `answer[i]` equals the product of every element in `nums` except `nums[i]`.

You must solve it **without using the division operator** and in O(n) time.

**Constraints:**
- `2 <= nums.length <= 10^5`
- `-30 <= nums[i] <= 30`
- The product of any prefix or suffix of `nums` fits in a 32-bit integer

## Examples

### Example 1

```
Input:  nums = [1, 2, 3, 4]
Output: [24, 12, 8, 6]

Trace:
  answer[0] = 2 * 3 * 4 = 24
  answer[1] = 1 * 3 * 4 = 12
  answer[2] = 1 * 2 * 4 = 8
  answer[3] = 1 * 2 * 3 = 6
```

### Example 2

```
Input:  nums = [-1, 1, 0, -3, 3]
Output: [0, 0, 9, 0, 0]

Trace:
  answer[0] = 1 * 0 * (-3) * 3 = 0      (zero in the product)
  answer[1] = (-1) * 0 * (-3) * 3 = 0    (zero in the product)
  answer[2] = (-1) * 1 * (-3) * 3 = 9    (only index that excludes the zero)
  answer[3] = (-1) * 1 * 0 * 3 = 0       (zero in the product)
  answer[4] = (-1) * 1 * 0 * (-3) = 0    (zero in the product)
```

## Solutions

### Approach 1 — Brute Force

**Intuition:** For each index `i`, multiply every other element together. This directly translates the problem statement into nested loops.

**Algorithm:**
1. For each index `i` from `0` to `n-1`:
   - Initialize a running product to 1.
   - Loop through every index `j`; if `j != i`, multiply the running product by `nums[j]`.
   - Store the result in `answer[i]`.

**Code:**
```python
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * n
        for i in range(n):
            prod = 1
            for j in range(n):
                if i != j:
                    prod *= nums[j]
            ans[i] = prod
        return ans
```

**Complexity:**
- **Time: O(n^2)** — Two nested loops each iterating over all `n` elements. For every element we scan the entire array, giving `n * n` multiplications.
- **Space: O(1)** extra (the output array is not counted as extra space per the problem's convention).

**When to use this approach:** Only when `n` is very small (e.g., `n <= 1000`) and you need a quick, obviously-correct implementation to validate test cases or serve as a reference for debugging an optimized solution.

---

### Approach 2 — Prefix and Suffix Product Arrays

**Intuition:** The product of all elements except `nums[i]` equals (product of everything to the left of `i`) multiplied by (product of everything to the right of `i`). Pre-computing these two products in separate arrays lets us answer each query in O(1).

**Algorithm:**
1. Build a `left_product` array where `left_product[i]` holds the product of all elements before index `i`. Start with `L = 1` (nothing to the left of index 0) and accumulate left-to-right.
2. Build a `right_product` array where `right_product[i]` holds the product of all elements after index `i`. Start with `R = 1` (nothing to the right of the last index) and accumulate right-to-left.
3. For each index `i`, set `answer[i] = left_product[i] * right_product[i]`.

**Code:**
```python
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left_product = [0] * n
        L = 1
        for i in range(n):
            left_product[i] = L
            L *= nums[i]

        right_product = [0] * n
        R = 1
        for i in range(n - 1, -1, -1):
            right_product[i] = R
            R *= nums[i]

        answer = [0] * n
        for i in range(n):
            answer[i] = left_product[i] * right_product[i]
        return answer
```

**Complexity:**
- **Time: O(n)** — Three sequential passes over the array (left products, right products, final multiplication), each doing O(n) work. Total: 3n operations.
- **Space: O(n)** extra — Two auxiliary arrays of size `n` (`left_product` and `right_product`).

**When to use this approach:** When you want a clear, easy-to-explain O(n) solution and memory is not a concern. This is the best version to present first in an interview because the logic maps directly to the intuition, making it easy for the interviewer to follow.

---

### Approach 3 — Optimized Single Array (O(1) Extra Space)

**Intuition:** We can eliminate the two extra arrays by reusing the output array. First, store left products directly in the output array. Then make a single right-to-left pass, maintaining a running right product in a variable, and multiply it into each position on the fly.

**Algorithm:**
1. First pass (left-to-right): fill `answer[i]` with the product of all elements to the left of `i`, using a running variable `L` starting at 1.
2. Second pass (right-to-left): maintain a running variable `R` starting at 1. For each index from `n-1` down to 0, multiply `answer[i]` by `R`, then update `R` by multiplying in `nums[i]`.
3. After both passes, `answer[i]` contains `left_product[i] * right_product[i]`.

**Code:**
```python
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [1] * n

        # Left pass: answer[i] accumulates the product of nums[0..i-1]
        L = 1
        for i in range(n):
            answer[i] = L
            L *= nums[i]

        # Right pass: multiply in the product of nums[i+1..n-1]
        R = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= R
            R *= nums[i]

        return answer
```

**Complexity:**
- **Time: O(n)** — Two passes over the array, each doing O(n) work. Total: 2n operations, a constant-factor improvement over Approach 2.
- **Space: O(1)** extra — Only two scalar variables (`L` and `R`). The output array does not count as extra space per the problem's convention.

**When to use this approach:** This is the go-to solution for production code and interviews when the follow-up asks for O(1) extra space. Use it whenever you need optimal time and space simultaneously, which is the case for the upper constraint of `n = 10^5`.

## Approach Comparison

| Approach | Time | Extra Space | Passes | Best For |
|---|---|---|---|---|
| Brute Force | O(n^2) | O(1) | n | Small inputs, correctness validation |
| Prefix & Suffix Arrays | O(n) | O(n) | 3 | Clarity in interviews, teaching the concept |
| Optimized Single Array | O(n) | O(1) | 2 | Production code, follow-up "can you do O(1) space?" |

## Key Takeaway

This problem teaches the **prefix/suffix decomposition** pattern: when you need to combine information from both sides of each element, build it from the left and from the right independently, then merge. The space optimization (folding suffix products into the output array) is a recurring trick — whenever you have two passes that produce intermediate arrays, check whether one can be computed in-place inside the result.

## Related Problems

- **42. Trapping Rain Water** — same left-max / right-max prefix/suffix decomposition
- **152. Maximum Product Subarray** — tracking running products with sign handling
- **265. Paint House II** — prefix/suffix min decomposition for O(nk) to O(n) optimization
- **334. Increasing Triplet Subsequence** — maintaining prefix state in a single pass
