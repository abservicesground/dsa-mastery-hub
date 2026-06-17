# Sort Colors (LeetCode #75)

## Problem Statement

Given an array with n objects colored red (0), white (1), or blue (2), sort them in-place so that objects of the same color are adjacent, with 0s, 1s, and 2s in order. One-pass with O(1) space.

**Constraints:**
- n == nums.length
- 1 ≤ n ≤ 300
- nums[i] is 0, 1, or 2

## Examples

**Example 1:**
```
Input: nums = [2,0,2,1,1,0]
Output: [0,0,1,1,2,2]
```

## Solutions

### Approach 1 — Dutch National Flag (Three-Way Partition)

**Intuition**
Three pointers: lo (boundary for 0s), mid (current), hi (boundary for 2s). Swap 0s to the front, 2s to the back, 1s stay in the middle.

**Code**
```python
def sortColors(self, nums):
    lo, mid, hi = 0, 0, len(nums) - 1
    while mid <= hi:
        if nums[mid] == 0:
            nums[lo], nums[mid] = nums[mid], nums[lo]
            lo += 1; mid += 1
        elif nums[mid] == 2:
            nums[mid], nums[hi] = nums[hi], nums[mid]
            hi -= 1
        else:
            mid += 1
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — single pass, in-place.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Dutch National Flag | O(n) | O(1) | Only approach needed |

## Key Takeaway

Dijkstra's Dutch National Flag algorithm partitions an array into three groups in a single pass. The key is not advancing mid when swapping with hi (since the swapped element hasn't been inspected yet). This generalizes to any three-way partitioning problem.

## Related Problems

- [Remove Element](../remove-element/) — #27
- [Remove Duplicates from Sorted Array](../remove-duplicates-from-sorted-array/) — #26
- [Merge Sorted Array](../merge-sorted-array/) — #88
