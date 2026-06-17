# Find Peak Element (LeetCode #162)

## Problem Statement

A peak element is strictly greater than its neighbors. Given an array, find a peak element's index. The array may have multiple peaks — return any. Must solve in O(log n).

## Solutions

### Approach 1 — Binary Search

**Intuition**
If nums[mid] < nums[mid+1], a peak exists to the right. Otherwise, a peak exists at mid or to the left.

**Code**
```python
def findPeakElement(self, nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo
```

**Complexity**
- Time: O(log n). Space: O(1).

## Related Problems
- [Binary Search](../binary-search/) — #704
- [Find Minimum in Rotated Sorted Array](../find-minimum-in-rotated-sorted-array/) — #153
