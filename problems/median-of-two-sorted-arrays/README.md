# Median of Two Sorted Arrays (LeetCode #4)

## Problem Statement

Given two sorted arrays `nums1` and `nums2`, return the median of the two sorted arrays. The overall run time complexity should be O(log(m+n)).

**Constraints:**
- 0 ≤ nums1.length, nums2.length ≤ 1000
- -10⁶ ≤ nums1[i], nums2[i] ≤ 10⁶

## Examples

**Example 1:**
```
Input: nums1 = [1,3], nums2 = [2]
Output: 2.0
Merged: [1,2,3], median = 2
```

**Example 2:**
```
Input: nums1 = [1,2], nums2 = [3,4]
Output: 2.5
Merged: [1,2,3,4], median = (2+3)/2 = 2.5
```

## Solutions

### Approach 1 — Binary Search on Partition

**Intuition**
Binary search on the smaller array to find a partition where all left elements ≤ all right elements. The partition splits both arrays into a left half and right half of equal total size.

**Code**
```python
def findMedianSortedArrays(self, nums1, nums2):
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2
        j = (m + n + 1) // 2 - i
        left1 = nums1[i-1] if i > 0 else float('-inf')
        right1 = nums1[i] if i < m else float('inf')
        left2 = nums2[j-1] if j > 0 else float('-inf')
        right2 = nums2[j] if j < n else float('inf')
        if left1 <= right2 and left2 <= right1:
            if (m + n) % 2 == 1:
                return max(left1, left2)
            return (max(left1, left2) + min(right1, right2)) / 2
        elif left1 > right2:
            hi = i - 1
        else:
            lo = i + 1
```

**Complexity**
- Time: O(log(min(m,n))). Space: O(1).

**When to use this approach**
- Best when: always — meets the O(log(m+n)) requirement.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Binary Search Partition | O(log min(m,n)) | O(1) | Optimal |

## Key Takeaway

This is one of the hardest binary search problems. The key insight: binary search on the partition position of the smaller array. A valid partition has max(left) ≤ min(right). Always binary search on the smaller array for O(log(min(m,n))) time.

## Related Problems

- [Binary Search](../binary-search/) — #704
- [Find Minimum in Rotated Sorted Array](../find-minimum-in-rotated-sorted-array/) — #153
- [Search in Rotated Sorted Array](../search-in-rotated-sorted-array/) — #33
