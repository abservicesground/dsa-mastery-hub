# Remove Duplicates from Sorted Array (LeetCode #26)

## Problem Statement

Given a sorted integer array `nums`, remove the duplicates in-place so each element appears only once. Return k, the number of unique elements. The first k elements of nums should contain the unique elements in order.

**Constraints:**
- 1 ≤ nums.length ≤ 3 × 10⁴
- -100 ≤ nums[i] ≤ 100
- nums is sorted in non-decreasing order

## Examples

**Example 1:**
```
Input: nums = [1,1,2]
Output: 2, nums = [1,2,_]
```

**Example 2:**
```
Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
```

## Solutions

### Approach 1 — Two Pointers

**Intuition**
Since the array is sorted, duplicates are adjacent. Use a write pointer starting at 1. For each element, if it differs from the previous unique element (nums[write-1]), write it and advance.

**Code**
```python
def removeDuplicates(self, nums):
    if not nums: return 0
    write = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[write - 1]:
            nums[write] = nums[i]
            write += 1
    return write
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — this is the optimal and only meaningful approach.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Two Pointers | O(n) | O(1) | Only approach needed |

## Key Takeaway

The slow/fast pointer technique for in-place array compaction: the fast pointer scans ahead, the slow pointer tracks the write position. The sorted property means duplicates are contiguous, so one comparison suffices. This pattern extends to "Remove Duplicates II" (allow at most 2 of each) by comparing with `nums[write-2]`.

## Related Problems

- [Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/) — #80 — Allow 2 copies
- [Remove Element](../remove-element/) — #27
- [Remove Duplicates from Sorted List](../remove-duplicates-from-sorted-list/) — #83
- [Move Zeroes](https://leetcode.com/problems/move-zeroes/) — #283
