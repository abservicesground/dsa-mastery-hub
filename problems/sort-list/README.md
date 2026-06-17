# Sort List (LeetCode #148)

## Problem Statement

Sort a linked list in O(n log n) time and O(1) space.

## Solutions

### Approach 1 — Merge Sort (Top-Down)

**Intuition:** Split list at midpoint using slow/fast pointers, recursively sort each half, merge.

**Code**
```python
def sortList(self, head):
    if not head or not head.next: return head
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    mid = slow.next
    slow.next = None
    left = self.sortList(head)
    right = self.sortList(mid)
    dummy = ListNode(0)
    curr = dummy
    while left and right:
        if left.val <= right.val:
            curr.next = left; left = left.next
        else:
            curr.next = right; right = right.next
        curr = curr.next
    curr.next = left or right
    return dummy.next
```

**Complexity:** Time O(n log n), Space O(log n) recursion.

## Related Problems
- [Merge Two Sorted Lists](../merge-two-sorted-lists/) — #21
- [Merge K Sorted Lists](../merge-k-sorted-lists/) — #23
