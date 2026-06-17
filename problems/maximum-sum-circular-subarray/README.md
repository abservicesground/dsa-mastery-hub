# Maximum Sum Circular Subarray (LeetCode #918)

## Problem Statement

Given a circular integer array, find the maximum sum subarray.

## Solutions

### Approach 1 — Kadane's with Min Subarray

**Intuition:** Max circular subarray = max(standard Kadane, total_sum - min_subarray). The circular case wraps around = total minus the minimum contiguous subarray.

**Code**
```python
def maxSubarraySumCircular(self, nums):
    max_sum = cur_max = float('-inf')
    min_sum = cur_min = float('inf')
    total = 0
    for num in nums:
        cur_max = max(cur_max + num, num)
        max_sum = max(max_sum, cur_max)
        cur_min = min(cur_min + num, num)
        min_sum = min(min_sum, cur_min)
        total += num
    return max_sum if max_sum < 0 else max(max_sum, total - min_sum)
```

**Complexity:** Time O(n), Space O(1).

## Related Problems
- [Maximum Subarray](../maximum-subarray/) — #53
