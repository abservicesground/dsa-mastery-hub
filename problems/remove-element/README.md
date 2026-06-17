# Remove Element (LeetCode #27)

## Problem Statement

Given an integer array `nums` and an integer `val`, remove all occurrences of val in-place. The order of elements may change. Return k, the number of elements not equal to val. The first k elements of nums should contain the elements not equal to val.

**Constraints:**
- 0 ≤ nums.length ≤ 100
- 0 ≤ nums[i] ≤ 50
- 0 ≤ val ≤ 100

## Examples

**Example 1:**
```
Input: nums = [3,2,2,3], val = 3
Output: 2, nums = [2,2,_,_]
```

**Example 2:**
```
Input: nums = [0,1,2,2,3,0,4,2], val = 2
Output: 5, nums = [0,1,4,0,3,_,_,_]
```

## Solutions

### Approach 1 — Two Pointers (Overwrite)

**Intuition**
Use a write pointer. Iterate through the array; whenever the current element ≠ val, write it to the write position and advance. The write pointer ends at k.

**Code**
```python
def removeElement(self, nums, val):
    write = 0
    for num in nums:
        if num != val:
            nums[write] = num
            write += 1
    return write
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: val is common — does minimal writes.
- Avoid when: val is rare (swap approach avoids unnecessary copies).

---

### Approach 2 — Two Pointers (Swap with End)

**Intuition**
When val is rare, swap it with the last element and shrink the array. This minimizes the number of assignments.

**Code**
```python
def removeElement(self, nums, val):
    i, n = 0, len(nums)
    while i < n:
        if nums[i] == val:
            nums[i] = nums[n - 1]
            n -= 1
        else:
            i += 1
    return n
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: val is rare — fewer assignments overall.
- Avoid when: order must be preserved (this changes order).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Overwrite | O(n) | O(1) | General purpose |
| Swap with End | O(n) | O(1) | val is rare |

## Key Takeaway

The "write pointer" pattern — maintaining a slow pointer for the write position while a fast pointer scans — is the foundation of many in-place array problems. It's the same technique used in Remove Duplicates, Move Zeroes, and similar problems.

## Related Problems

- [Remove Duplicates from Sorted Array](../remove-duplicates-from-sorted-array/) — #26
- [Move Zeroes](https://leetcode.com/problems/move-zeroes/) — #283
- [Remove Linked List Elements](https://leetcode.com/problems/remove-linked-list-elements/) — #203
- [Remove Duplicates from Sorted List](../remove-duplicates-from-sorted-list/) — #83
