# Odd Even Linked List (LeetCode #328)

## Problem Statement

Group all odd-indexed nodes followed by even-indexed nodes. First node is odd, second is even.

## Solutions

### Approach 1 — Two Pointers

**Code**
```python
def oddEvenList(self, head):
    if not head: return head
    odd = head
    even = head.next
    even_head = even
    while even and even.next:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next
    odd.next = even_head
    return head
```

**Complexity:** Time O(n), Space O(1).

## Related Problems
- [Reverse Linked List](../reverse-linked-list/) — #206
- [Swap Nodes in Pairs](../swap-nodes-in-pairs/) — #24
