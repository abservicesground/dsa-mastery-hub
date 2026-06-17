# 3Sum Closest (LeetCode #16)

## Problem Statement

Given an integer array `nums` of length n and an integer `target`, find three integers in nums such that the sum is closest to target. Return the sum. Each input has exactly one solution.

**Constraints:**
- 3 ≤ nums.length ≤ 500
- -1000 ≤ nums[i] ≤ 1000
- -10⁴ ≤ target ≤ 10⁴

## Examples

**Example 1:**
```
Input: nums = [-1,2,1,-4], target = 1
Output: 2
(-1 + 2 + 1 = 2) is closest to target 1.
```

## Solutions

### Approach 1 — Sort + Two Pointers

**Intuition**
Same strategy as 3Sum: sort the array, fix one element, use two pointers for the remaining pair. Instead of finding exact sum = 0, track the sum closest to target.

**Algorithm**
1. Sort nums.
2. For each i, set left = i+1, right = n-1.
3. Compute sum. If closer to target than current best, update. Move pointers based on comparison with target.
4. Early return if sum == target.

**Code**
```python
def threeSumClosest(self, nums, target):
    nums.sort()
    closest = float('inf')
    for i in range(len(nums) - 2):
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if abs(total - target) < abs(closest - target):
                closest = total
            if total < target:
                left += 1
            elif total > target:
                right -= 1
            else:
                return target
    return closest
```

**Complexity**
- Time: O(n²) — sort is O(n log n), two-pointer scan is O(n²).
- Space: O(1) extra.

**When to use this approach**
- Best when: always — optimal approach. Direct extension of 3Sum.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Sort + Two Pointers | O(n²) | O(1) | Only approach needed |

## Key Takeaway

3Sum Closest is 3Sum with a relaxed condition: instead of exact match, find the closest. The same sort + two-pointer framework applies. The key modification is tracking the minimum absolute difference rather than checking for zero.

## Related Problems

- [3Sum](../three-sum/) — #15 — Find exact sum = 0
- [4Sum](https://leetcode.com/problems/4sum/) — #18 — Extend to 4 numbers
- [Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) — #167
- [Container With Most Water](../container-with-most-water/) — #11
