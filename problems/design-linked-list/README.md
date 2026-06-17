# Design Linked List (LeetCode #707)

## Problem Statement

Design a singly linked list with operations: get(index), addAtHead(val), addAtTail(val), addAtIndex(index, val), deleteAtIndex(index).

**Constraints:**
- 0 ≤ index, val ≤ 1000
- At most 2000 calls total

## Examples

**Example 1:**
```
MyLinkedList obj = new MyLinkedList()
obj.addAtHead(1)       → [1]
obj.addAtTail(3)       → [1,3]
obj.addAtIndex(1, 2)   → [1,2,3]
obj.get(1)             → 2
obj.deleteAtIndex(1)   → [1,3]
obj.get(1)             → 3
```

## Solutions

### Approach 1 — Singly Linked List with Sentinel

**Intuition**
Use a dummy head (sentinel) node to simplify edge cases for head insertion/deletion. Track size to validate indices.

**Code**
```python
class ListNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None

class MyLinkedList:
    def __init__(self):
        self.sentinel = ListNode(0)
        self.size = 0

    def get(self, index):
        if index < 0 or index >= self.size: return -1
        curr = self.sentinel.next
        for _ in range(index): curr = curr.next
        return curr.val

    def addAtHead(self, val):
        self.addAtIndex(0, val)

    def addAtTail(self, val):
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index, val):
        if index > self.size: return
        index = max(0, index)
        prev = self.sentinel
        for _ in range(index): prev = prev.next
        node = ListNode(val)
        node.next = prev.next
        prev.next = node
        self.size += 1

    def deleteAtIndex(self, index):
        if index < 0 or index >= self.size: return
        prev = self.sentinel
        for _ in range(index): prev = prev.next
        prev.next = prev.next.next
        self.size -= 1
```

**Complexity**
- Time: O(n) per operation. Space: O(n) for stored elements.

**When to use this approach**
- Best when: understanding linked list fundamentals.

## Approach Comparison

| Approach | Time per op | Space | Best For |
|----------|------------|-------|----------|
| Singly + Sentinel | O(n) | O(n) | Fundamentals |

## Key Takeaway

The sentinel (dummy head) node eliminates special-casing for head operations. Combined with size tracking, it makes index validation straightforward. This is the foundation for understanding more complex linked list problems.

## Related Problems

- [Reverse Linked List](../reverse-linked-list/) — #206
- [Merge Two Sorted Lists](../merge-two-sorted-lists/) — #21
- [Remove Nth Node From End of List](../remove-nth-node-from-end-of-list/) — #19
