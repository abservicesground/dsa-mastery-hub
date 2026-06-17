# Swap Nodes in Pairs (LeetCode #24)

## Problem Statement

Given a linked list, swap every two adjacent nodes and return its head. Do not modify values — only nodes can be changed.

**Constraints:**
- 0 ≤ number of nodes ≤ 100

## Examples

**Example 1:**
```
Input: head = [1,2,3,4]
Output: [2,1,4,3]
```

## Solutions

### Approach 1 — Iterative

**Code**
```python
def swapPairs(self, head):
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next and prev.next.next:
        first = prev.next
        second = prev.next.next
        first.next = second.next
        second.next = first
        prev.next = second
        prev = first
    return dummy.next
```

**Complexity**
- Time: O(n). Space: O(1).

## Key Takeaway

Special case of Reverse Nodes in k-Group with k=2. The dummy node handles the edge case of swapping the first pair cleanly.

## Related Problems

- [Reverse Linked List](../reverse-linked-list/) — #206
- [Reverse Nodes in k-Group](../reverse-nodes-in-k-group/) — #25
