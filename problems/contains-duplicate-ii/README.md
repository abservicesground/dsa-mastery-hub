# Contains Duplicate II (LeetCode #219)

## Problem Statement

Given an array `nums` and integer `k`, return true if there are two distinct indices i and j such that nums[i] == nums[j] and |i - j| ≤ k.

## Solutions

### Approach 1 — Sliding Window Hash Set

**Code**
```python
def containsNearbyDuplicate(self, nums, k):
    seen = set()
    for i, num in enumerate(nums):
        if num in seen: return True
        seen.add(num)
        if len(seen) > k:
            seen.remove(nums[i - k])
    return False
```

**Complexity**
- Time: O(n). Space: O(k).

## Related Problems
- [Contains Duplicate](../contains-duplicate/) — #217
