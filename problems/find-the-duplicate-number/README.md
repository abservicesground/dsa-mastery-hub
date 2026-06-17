# Find the Duplicate Number (LeetCode #287)

## Problem Statement

Given an array of n + 1 integers where each integer is in [1, n], find the duplicate number. Must use O(1) extra space and not modify the array.

**Constraints:**
- 1 ≤ n ≤ 10⁵
- nums.length == n + 1

## Examples

**Example 1:**
```
Input: nums = [1,3,4,2,2]
Output: 2
```

## Solutions

### Approach 1 — Floyd's Cycle Detection

**Intuition**
Treat nums as a linked list: index → nums[index]. The duplicate creates a cycle. Floyd's finds the entry point.

**Code**
```python
def findDuplicate(self, nums):
    slow = fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast: break
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow
```

**Complexity**
- Time: O(n). Space: O(1).

## Key Takeaway

The index-as-pointer trick transforms this into a linked list cycle problem. Floyd's algorithm finds the duplicate without extra space.

## Related Problems

- [Linked List Cycle II](../linked-list-cycle-ii/) — #142
- [Missing Number](../missing-number/) — #268
