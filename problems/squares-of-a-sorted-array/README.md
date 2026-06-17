# Squares of a Sorted Array (LeetCode #977)

## Problem Statement

Given a sorted array, return an array of the squares sorted in non-decreasing order.

## Solutions

### Approach 1 — Two Pointers

**Code**
```python
def sortedSquares(self, nums):
    n = len(nums)
    result = [0] * n
    left, right = 0, n - 1
    for i in range(n - 1, -1, -1):
        if abs(nums[left]) > abs(nums[right]):
            result[i] = nums[left] ** 2
            left += 1
        else:
            result[i] = nums[right] ** 2
            right -= 1
    return result
```

**Complexity**
- Time: O(n). Space: O(n).

## Related Problems
- [Merge Sorted Array](../merge-sorted-array/) — #88
