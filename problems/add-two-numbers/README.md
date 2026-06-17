# Add Two Numbers (LeetCode #2)

## Problem Statement

Given two non-empty linked lists representing non-negative integers in reverse order, return their sum as a linked list.

**Constraints:** Number of nodes in [1, 100], 0 ≤ Node.val ≤ 9

## Examples
```
Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8] (342 + 465 = 807)
```

## Solutions

### Approach 1 — Elementary Math (Carry)

**Code**
```python
def addTwoNumbers(self, l1, l2):
    dummy = ListNode(0)
    curr = dummy
    carry = 0
    while l1 or l2 or carry:
        val = carry
        if l1: val += l1.val; l1 = l1.next
        if l2: val += l2.val; l2 = l2.next
        carry, val = divmod(val, 10)
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next
```

**Complexity:** Time O(max(m,n)), Space O(max(m,n)).

## Key Takeaway

Process both lists simultaneously with a carry variable. The dummy head simplifies list construction. The `or carry` in the loop condition handles the final carry (e.g., 99 + 1 = 100).

## Related Problems
- [Add Binary](../add-binary/) — #67
- [Plus One](../plus-one/) — #66
