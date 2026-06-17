# 4Sum (LeetCode #18)

## Problem Statement

Given an array `nums` of n integers, return all unique quadruplets [a, b, c, d] such that a + b + c + d == target. The solution set must not contain duplicate quadruplets.

**Constraints:**
- 1 ≤ nums.length ≤ 200
- -10⁹ ≤ nums[i] ≤ 10⁹
- -10⁹ ≤ target ≤ 10⁹

## Examples

**Example 1:**
```
Input: nums = [1,0,-1,0,-2,2], target = 0
Output: [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
```

## Solutions

### Approach 1 — Sort + Two Pointers (k-Sum Generalization)

**Intuition**
Extend 3Sum: fix two elements with nested loops, then use two pointers for the remaining pair. Skip duplicates at each level.

**Algorithm**
1. Sort the array.
2. Two nested loops for first two elements (skip duplicates).
3. Two-pointer scan for the remaining pair.

**Code**
```python
def fourSum(self, nums, target):
    nums.sort()
    result = []
    n = len(nums)
    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i-1]: continue
        for j in range(i + 1, n - 2):
            if j > i + 1 and nums[j] == nums[j-1]: continue
            left, right = j + 1, n - 1
            while left < right:
                total = nums[i] + nums[j] + nums[left] + nums[right]
                if total == target:
                    result.append([nums[i], nums[j], nums[left], nums[right]])
                    while left < right and nums[left] == nums[left+1]: left += 1
                    while left < right and nums[right] == nums[right-1]: right -= 1
                    left += 1; right -= 1
                elif total < target:
                    left += 1
                else:
                    right -= 1
    return result
```

**Complexity**
- Time: O(n³). Space: O(1) extra.

**When to use this approach**
- Best when: always — standard k-Sum pattern.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Sort + Two Pointers | O(n³) | O(1) | Optimal |

## Key Takeaway

4Sum extends 3Sum which extends 2Sum. The general k-Sum pattern: sort, fix k-2 elements with nested loops, use two pointers for the last pair. Each added element adds one factor of n to the time complexity. Duplicate skipping at each loop level ensures uniqueness.

## Related Problems

- [Two Sum](../two-sum/) — #1
- [3Sum](../three-sum/) — #15
- [3Sum Closest](../three-sum-closest/) — #16
- [Container With Most Water](../container-with-most-water/) — #11
