# Rotate Array (LeetCode #189)

## Problem Statement

Given an integer array, rotate it to the right by k steps.

**Constraints:** 1 ≤ nums.length ≤ 10⁵, 0 ≤ k ≤ 10⁵

## Examples
```
Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]
```

## Solutions

### Approach 1 — Reverse Three Times

**Intuition:** Reverse entire array, then reverse first k elements, then reverse the rest.

**Code**
```python
def rotate(self, nums, k):
    k %= len(nums)
    nums.reverse()
    nums[:k] = nums[:k][::-1]
    nums[k:] = nums[k:][::-1]
```

**Complexity:** Time O(n), Space O(1).

## Key Takeaway

The triple-reverse trick achieves in-place rotation. This works because reversing the whole array puts elements in the right positions but backwards, and the two partial reverses fix the ordering within each half.

## Related Problems
- [Rotate Image](../rotate-image/) — #48
- [Reverse String](../reverse-string/) — #344
