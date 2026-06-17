# Merge Sorted Array (LeetCode #88)

## Problem Statement

Given two integer arrays `nums1` and `nums2`, sorted in non-decreasing order, and two integers m and n representing the number of elements in each. Merge nums2 into nums1 in-place so that nums1 is sorted. nums1 has length m + n, where the last n elements are set to 0 and should be ignored.

**Constraints:**
- nums1.length == m + n
- nums2.length == n
- 0 ≤ m, n ≤ 200
- -10⁹ ≤ nums1[i], nums2[j] ≤ 10⁹

## Examples

**Example 1:**
```
Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
Output: [1,2,2,3,5,6]
```

**Example 2:**
```
Input: nums1 = [1], m = 1, nums2 = [], n = 0
Output: [1]
```

## Solutions

### Approach 1 — Three Pointers (Merge from End)

**Intuition**
Start filling nums1 from the back. Compare the largest unmerged elements from both arrays and place the larger one at the current position. This avoids overwriting elements we haven't processed yet.

**Algorithm**
1. Set pointer p1 = m-1 (end of nums1 data), p2 = n-1 (end of nums2), write = m+n-1.
2. While both pointers are valid, place the larger element at write position.
3. Copy remaining nums2 elements (nums1 elements are already in place).

**Code**
```python
def merge(self, nums1, m, nums2, n):
    p1, p2, write = m - 1, n - 1, m + n - 1
    while p1 >= 0 and p2 >= 0:
        if nums1[p1] > nums2[p2]:
            nums1[write] = nums1[p1]
            p1 -= 1
        else:
            nums1[write] = nums2[p2]
            p2 -= 1
        write -= 1
    nums1[:p2 + 1] = nums2[:p2 + 1]
```

**Complexity**
- Time: O(m + n) — single pass.
- Space: O(1) — in-place.

**When to use this approach**
- Best when: in-place merge is required. This is the optimal and expected solution.
- Avoid when: never — this is always the right approach for this problem.

---

### Approach 2 — Sort After Copy

**Intuition**
Copy nums2 into the empty slots of nums1, then sort. Simple but not optimal.

**Code**
```python
def merge(self, nums1, m, nums2, n):
    nums1[m:] = nums2
    nums1.sort()
```

**Complexity**
- Time: O((m+n) log(m+n)). Space: O(1) in-place sort.

**When to use this approach**
- Best when: quick and dirty, code golf.
- Avoid when: interviewer expects O(m+n) time.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Three Pointers (End) | O(m+n) | O(1) | Optimal, interview answer |
| Sort After Copy | O((m+n)log(m+n)) | O(1) | Quick implementation |

## Key Takeaway

Merging from the end avoids the overwrite problem that makes forward merging in-place impossible. This "fill from the back" trick applies whenever you need to expand an array in-place — the empty space at the end is your scratch area.

## Related Problems

- [Merge Two Sorted Lists](../merge-two-sorted-lists/) — #21 — Linked list version
- [Merge k Sorted Lists](../merge-k-sorted-lists/) — #23
- [Sort an Array](https://leetcode.com/problems/sort-an-array/) — #912
- [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) — #977
