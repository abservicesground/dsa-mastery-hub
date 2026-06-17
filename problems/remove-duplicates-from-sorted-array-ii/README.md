# Remove Duplicates from Sorted Array II (LeetCode #80)

## Problem Statement

Given a sorted array `nums`, remove duplicates in-place such that each element appears at most twice. Return the new length k, with the first k elements of nums containing the result.

**Constraints:**
- 1 ≤ nums.length ≤ 3 × 10⁴
- -10⁴ ≤ nums[i] ≤ 10⁴
- nums is sorted in non-decreasing order

## Examples

**Example 1:**
```
Input: nums = [1,1,1,2,2,3]
Output: 5, nums = [1,1,2,2,3,_]
```

## Solutions

### Approach 1 — Two Pointers (Generalized)

**Intuition**
Maintain a write pointer k. For each element, place it at position k if either k < 2 (first two elements always valid) or the element differs from nums[k-2] (allows at most 2 duplicates).

**Code**
```python
def removeDuplicates(self, nums):
    k = 0
    for num in nums:
        if k < 2 or num != nums[k - 2]:
            nums[k] = num
            k += 1
    return k
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — generalizes to "at most K duplicates" by changing 2 to K.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Two Pointers | O(n) | O(1) | Only approach needed |

## Key Takeaway

The condition `k < 2 or num != nums[k-2]` is elegant because it generalizes: for "allow at most K duplicates," compare against `nums[k-K]`. This avoids tracking counts explicitly.

## Related Problems

- [Remove Duplicates from Sorted Array](../remove-duplicates-from-sorted-array/) — #26 — At most 1
- [Remove Element](../remove-element/) — #27
- [Merge Sorted Array](../merge-sorted-array/) — #88
