# Max Number of K-Sum Pairs (LeetCode #1679)

## Problem Statement

Given an array `nums` and integer `k`, in one operation pick two numbers that sum to k and remove them. Return the max number of operations.

**Constraints:**
- 1 ≤ nums.length ≤ 10⁵
- 1 ≤ nums[i] ≤ 10⁹
- 1 ≤ k ≤ 10⁹

## Examples

**Example 1:**
```
Input: nums = [1,2,3,4], k = 5
Output: 2
Pairs: (1,4) and (2,3)
```

## Solutions

### Approach 1 — Hash Map (Counter)

**Code**
```python
def maxOperations(self, nums, k):
    from collections import Counter
    count = Counter(nums)
    ops = 0
    for num in count:
        complement = k - num
        if complement in count:
            if num == complement:
                ops += count[num] // 2
            elif num < complement:
                ops += min(count[num], count[complement])
    return ops
```

**Complexity**
- Time: O(n). Space: O(n).

---

### Approach 2 — Sort + Two Pointers

**Code**
```python
def maxOperations(self, nums, k):
    nums.sort()
    left, right = 0, len(nums) - 1
    ops = 0
    while left < right:
        s = nums[left] + nums[right]
        if s == k:
            ops += 1; left += 1; right -= 1
        elif s < k: left += 1
        else: right -= 1
    return ops
```

**Complexity**
- Time: O(n log n). Space: O(1).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Counter | O(n) | O(n) | Fastest |
| Two Pointers | O(n log n) | O(1) | Space-efficient |

## Key Takeaway

This is "Two Sum" extended to counting all valid pairs. Both Counter and two-pointer approaches work; the Counter approach avoids sorting but uses more space.

## Related Problems

- [Two Sum](../two-sum/) — #1
- [Two Sum II](../two-sum-ii-input-array-is-sorted/) — #167
- [3Sum](../three-sum/) — #15
