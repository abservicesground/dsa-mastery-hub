# First Bad Version (LeetCode #278)

## Problem Statement

You are a product manager with n versions [1, 2, ..., n]. One version is bad, and all subsequent versions are bad too. Given an API `isBadVersion(version)`, find the first bad version. Minimize API calls.

**Constraints:**
- 1 ≤ bad ≤ n ≤ 2³¹ - 1

## Examples

**Example 1:**
```
Input: n = 5, bad = 4
Calls: isBadVersion(3) → false, isBadVersion(5) → true, isBadVersion(4) → true
Output: 4
```

## Solutions

### Approach 1 — Binary Search

**Intuition**
Classic binary search on a boolean predicate. The versions form [good, good, ..., bad, bad, ...]. Find the leftmost bad version.

**Code**
```python
def firstBadVersion(self, n):
    left, right = 1, n
    while left < right:
        mid = left + (right - left) // 2
        if isBadVersion(mid):
            right = mid
        else:
            left = mid + 1
    return left
```

**Complexity**
- Time: O(log n). Space: O(1).

**When to use this approach**
- Best when: only approach. This is a direct application of binary search on a monotonic predicate.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Binary Search | O(log n) | O(1) | Only approach |

## Key Takeaway

This is binary search in its purest form: searching for a boundary in a monotonic sequence. The pattern "find leftmost True in [False, ..., True]" is the same template used in search insert position, finding minimum in rotated array, and capacity-style problems. Note `left + (right - left) // 2` prevents integer overflow.

## Related Problems

- [Binary Search](../binary-search/) — #704
- [Search Insert Position](https://leetcode.com/problems/search-insert-position/) — #35
- [Find Minimum in Rotated Sorted Array](../find-minimum-in-rotated-sorted-array/) — #153
- [Koko Eating Bananas](../koko-eating-bananas/) — #875 — Binary search on answer
