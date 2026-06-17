# Minimum Operations to Reduce X to Zero (LeetCode #1658)

## Problem Statement

Given an array and integer x, find the minimum number of operations to reduce x to 0. Each operation removes an element from the left or right end.

## Solutions

### Approach 1 — Sliding Window (Complement)

**Intuition:** Finding min elements from edges that sum to x = finding max subarray in the middle that sums to total - x.

**Code**
```python
def minOperations(self, nums, x):
    target = sum(nums) - x
    if target < 0: return -1
    if target == 0: return len(nums)
    max_len = -1
    curr_sum = 0
    left = 0
    for right in range(len(nums)):
        curr_sum += nums[right]
        while curr_sum > target:
            curr_sum -= nums[left]
            left += 1
        if curr_sum == target:
            max_len = max(max_len, right - left + 1)
    return len(nums) - max_len if max_len != -1 else -1
```

**Complexity:** Time O(n), Space O(1).

## Related Problems
- [Minimum Size Subarray Sum](../minimum-size-subarray-sum/) — #209
- [Maximum Subarray](../maximum-subarray/) — #53
