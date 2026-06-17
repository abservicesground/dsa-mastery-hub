# Remove Duplicates from Sorted List (LeetCode #83)

## Problem Statement

Given the head of a sorted linked list, delete all duplicates such that each element appears only once. Return the sorted list.

**Constraints:**
- 0 ≤ number of nodes ≤ 300
- -100 ≤ Node.val ≤ 100
- List is sorted in ascending order

## Examples

**Example 1:**
```
Input: 1 → 1 → 2
Output: 1 → 2
```

**Example 2:**
```
Input: 1 → 1 → 2 → 3 → 3
Output: 1 → 2 → 3
```

## Solutions

### Approach 1 — Iterative

**Intuition**
Since the list is sorted, duplicates are adjacent. For each node, if its value equals the next node's value, skip the next node by updating the pointer.

**Code**
```python
def deleteDuplicates(self, head):
    current = head
    while current and current.next:
        if current.val == current.next.val:
            current.next = current.next.next
        else:
            current = current.next
    return head
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — simple and optimal.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Iterative | O(n) | O(1) | Only approach needed |

## Key Takeaway

The linked list version of "remove duplicates from sorted array." Since the list is sorted, we only compare adjacent nodes. The key operation is pointer reassignment: `current.next = current.next.next` skips the duplicate.

## Related Problems

- [Remove Duplicates from Sorted Array](../remove-duplicates-from-sorted-array/) — #26 — Array version
- [Remove Duplicates from Sorted List II](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/) — #82 — Remove all duplicates
- [Remove Linked List Elements](https://leetcode.com/problems/remove-linked-list-elements/) — #203
