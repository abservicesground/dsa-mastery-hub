# Reverse Nodes in k-Group (LeetCode #25)

## Problem Statement

Given a linked list, reverse the nodes in groups of k. If the remaining nodes are fewer than k, leave them as-is.

**Constraints:**
- 1 ≤ k ≤ n ≤ 5000
- 0 ≤ Node.val ≤ 1000

## Examples

**Example 1:**
```
Input: head = [1,2,3,4,5], k = 2
Output: [2,1,4,3,5]
```

## Solutions

### Approach 1 — Iterative

**Intuition**
Count nodes to check if k nodes remain. If yes, reverse the next k nodes. Use a dummy head to simplify pointer management. Track the node before each group and the node after.

**Code**
```python
def reverseKGroup(self, head, k):
    dummy = ListNode(0, head)
    prev_group = dummy
    while True:
        kth = prev_group
        for _ in range(k):
            kth = kth.next
            if not kth: return dummy.next
        next_group = kth.next
        prev, curr = kth.next, prev_group.next
        for _ in range(k):
            curr.next, prev, curr = prev, curr, curr.next
        tmp = prev_group.next
        prev_group.next = prev
        prev_group = tmp
    return dummy.next
```

**Complexity**
- Time: O(n). Space: O(1).

## Key Takeaway

This combines linked list reversal with group tracking. The dummy node and "previous group end" pointer simplify reconnecting reversed groups.

## Related Problems

- [Reverse Linked List](../reverse-linked-list/) — #206
- [Reorder List](../reorder-list/) — #143
