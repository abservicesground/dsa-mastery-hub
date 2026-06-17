# Linked List Cycle II (LeetCode #142)

## Problem Statement

Given a linked list, return the node where the cycle begins. If no cycle, return null.

**Constraints:**
- Number of nodes in [0, 10⁴]
- -10⁵ ≤ Node.val ≤ 10⁵

## Solutions

### Approach 1 — Floyd's with Phase 2

**Intuition**
Phase 1: slow/fast pointers detect cycle (they meet inside the cycle). Phase 2: reset one pointer to head. Move both one step at a time — they meet at the cycle start. This works because the distance from head to cycle start equals the distance from meeting point to cycle start (going around the cycle).

**Code**
```python
def detectCycle(self, head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            slow = head
            while slow != fast:
                slow = slow.next
                fast = fast.next
            return slow
    return None
```

**Complexity**
- Time: O(n). Space: O(1).

## Key Takeaway

Floyd's algorithm Phase 2 is the elegant part: the mathematical proof that the meeting point is equidistant from the cycle start as the head is. This comes from the relationship: distance(head→start) = distance(meetPoint→start) mod cycleLength.

## Related Problems

- [Linked List Cycle](../linked-list-cycle/) — #141
- [Happy Number](../happy-number/) — #202 — Floyd's in non-list form
