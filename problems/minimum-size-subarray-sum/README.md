# Minimum Size Subarray Sum (LeetCode #209)

## Problem Statement

Given an array of positive integers `nums` and a positive integer `target`, return the minimal length of a subarray whose sum is ≥ target. If no such subarray exists, return 0.

**Constraints:**
- 1 ≤ target ≤ 10⁹
- 1 ≤ nums.length ≤ 10⁵
- 1 ≤ nums[i] ≤ 10⁴

## Examples

**Example 1:**
```
Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Subarray [4,3] has sum 7, length 2.
```

**Example 2:**
```
Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0
No subarray sums to 11.
```

## Solutions

### Approach 1 — Sliding Window

**Intuition**
Since all elements are positive, expanding the window increases the sum and shrinking decreases it. Use a variable-size sliding window: expand right until sum ≥ target, then shrink left while maintaining the condition, tracking the minimum length.

**Algorithm**
1. Initialize left = 0, current_sum = 0, min_len = infinity.
2. Expand right pointer, adding nums[right] to sum.
3. While sum ≥ target: update min_len, subtract nums[left], move left forward.
4. Return min_len if found, else 0.

**Code**
```python
def minSubArrayLen(self, target, nums):
    left = 0
    current_sum = 0
    min_len = float('inf')
    for right in range(len(nums)):
        current_sum += nums[right]
        while current_sum >= target:
            min_len = min(min_len, right - left + 1)
            current_sum -= nums[left]
            left += 1
    return min_len if min_len != float('inf') else 0
```

**Complexity**
- Time: O(n) — each element added and removed from window at most once.
- Space: O(1).

**When to use this approach**
- Best when: all elements are positive. The monotonicity of sum enables the sliding window.
- Avoid when: array has negative numbers (need prefix sums + binary search instead).

---

### Approach 2 — Prefix Sum + Binary Search

**Intuition**
Build prefix sums (monotonically increasing since all positive). For each starting index, binary search for the smallest ending index where prefix[end] - prefix[start] ≥ target.

**Code**
```python
def minSubArrayLen(self, target, nums):
    import bisect
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    min_len = float('inf')
    for i in range(n):
        needed = prefix[i] + target
        j = bisect.bisect_left(prefix, needed, i + 1)
        if j <= n:
            min_len = min(min_len, j - i)
    return min_len if min_len != float('inf') else 0
```

**Complexity**
- Time: O(n log n). Space: O(n).

**When to use this approach**
- Best when: you need O(n log n) and the follow-up asks for it, or when elements can be negative.
- Avoid when: sliding window works (O(n) is better).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Sliding Window | O(n) | O(1) | Optimal for positive arrays |
| Prefix Sum + Binary Search | O(n log n) | O(n) | Handles negatives, follow-up |

## Key Takeaway

Variable-size sliding window works when the constraint (sum ≥ target) is monotonic — adding elements can only help, removing can only hurt. This is the template for all "minimum window" problems on arrays with positive values: expand until valid, shrink while still valid, track minimum.

## Related Problems

- [Maximum Subarray](../maximum-subarray/) — #53
- [Minimum Window Substring](../minimum-window-substring/) — #76 — Same shrink pattern
- [Longest Substring Without Repeating Characters](../longest-substring-without-repeating-characters/) — #3
- [Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) — #713
- [Max Consecutive Ones III](../max-consecutive-ones-iii/) — #1004
