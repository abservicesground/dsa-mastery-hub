# Missing Number (LeetCode #268)

## Problem Statement

Given an array `nums` containing `n` distinct numbers in the range `[0, n]`, return the one number in the range that is missing from the array.

**Constraints:**
- n == nums.length
- 1 ≤ n ≤ 10⁴
- 0 ≤ nums[i] ≤ n
- All numbers in `nums` are unique

## Examples

**Example 1:**
```
Input: nums = [3, 0, 1]
Output: 2

Range [0, 3] contains {0, 1, 2, 3}.
Array has {0, 1, 3}. Missing: 2.
```

**Example 2:**
```
Input: nums = [0, 1]
Output: 2

Range [0, 2] contains {0, 1, 2}.
Array has {0, 1}. Missing: 2.
```

**Example 3:**
```
Input: nums = [9,6,4,2,3,5,7,0,1]
Output: 8

Range [0, 9]. Sum should be 45, actual sum is 37. Missing: 8.
```

## Solutions

### Approach 1 — Gauss Sum (Math)

**Intuition**
The sum of 0 to n is n(n+1)/2. Subtract the actual sum of the array — the difference is the missing number.

**Algorithm**
1. Compute expected sum = n * (n + 1) / 2.
2. Compute actual sum of the array.
3. Return expected - actual.

**Code**
```python
def missingNumber(self, nums: list[int]) -> int:
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(nums)
```

**Complexity**
- Time: O(n) — single pass to compute sum.
- Space: O(1) — only arithmetic variables.

**When to use this approach**
- Best when: you want the simplest, most intuitive solution.
- Avoid when: n is very large and integer overflow is a concern (not an issue in Python, but matters in C++/Java without long).

---

### Approach 2 — XOR Cancellation

**Intuition**
XOR is self-inverse: a ^ a = 0. XOR all indices 0..n with all array values. Every number that appears in both cancels out, leaving only the missing number.

**Algorithm**
1. Initialize result = n.
2. For each index i, XOR result with both i and nums[i].
3. Return result.

**Code**
```python
def missingNumber(self, nums: list[int]) -> int:
    xor_result = len(nums)
    for i, num in enumerate(nums):
        xor_result ^= i ^ num
    return xor_result
```

**Complexity**
- Time: O(n) — single pass.
- Space: O(1) — one variable.

**When to use this approach**
- Best when: you want to avoid any overflow risk (XOR stays bounded) or want to demonstrate bit manipulation skill.
- Avoid when: the Gauss sum approach is clearer for your audience.

---

### Approach 3 — Sorting

**Intuition**
Sort the array. The missing number is at the first index where `nums[i] != i`. If no such index, the missing number is `n`.

**Algorithm**
1. Sort nums.
2. Iterate; return i where nums[i] ≠ i.
3. If loop completes, return n.

**Code**
```python
def missingNumber(self, nums: list[int]) -> int:
    nums.sort()
    for i, num in enumerate(nums):
        if num != i:
            return i
    return len(nums)
```

**Complexity**
- Time: O(n log n) — dominated by sorting.
- Space: O(1) — in-place sort.

**When to use this approach**
- Best when: you want a solution that's easy to verify visually.
- Avoid when: O(n) is required — sorting is unnecessary overhead.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Gauss Sum | O(n) | O(1) | Simplest and fastest |
| XOR | O(n) | O(1) | No overflow risk, bit manipulation practice |
| Sorting | O(n log n) | O(1) | Easy to verify, debugging |

## Key Takeaway

"Find the one missing/extra element" problems have two canonical O(n)/O(1) techniques: Gauss sum (expected minus actual) and XOR cancellation (paired elements cancel). Both avoid extra space and generalize — Gauss sum extends to "find missing in any arithmetic sequence," XOR extends to "find the single non-duplicate."

## Related Problems

- [Single Number](https://leetcode.com/problems/single-number/) — #136 — XOR cancellation for duplicates
- [Counting Bits](../counting-bits/) — #338 — Bit manipulation DP
- [Find All Numbers Disappeared in an Array](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/) — #448
- [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) — #41
- [Number of 1 Bits](../number-of-1-bits/) — #191
