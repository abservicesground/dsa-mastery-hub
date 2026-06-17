# Palindrome Linked List (LeetCode #234)

## Problem Statement

Given the head of a singly linked list, determine if it is a palindrome in O(n) time and O(1) space.

**Constraints:**
- Number of nodes in [1, 10⁵]
- 0 ≤ Node.val ≤ 9

## Examples

**Example 1:**
```
Input: head = [1,2,2,1]
Output: true
```

## Solutions

### Approach 1 — Reverse Second Half

**Intuition**
Find the middle (slow/fast pointers), reverse the second half, then compare both halves node by node.

**Code**
```python
def isPalindrome(self, head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    prev = None
    while slow:
        slow.next, prev, slow = prev, slow, slow.next
    while prev:
        if head.val != prev.val:
            return False
        head = head.next
        prev = prev.next
    return True
```

**Complexity**
- Time: O(n). Space: O(1).

## Key Takeaway

Combines two fundamental linked list techniques: (1) finding the middle with slow/fast pointers, and (2) reversing a linked list. Together they solve palindrome checking without extra space.

## Related Problems

- [Reverse Linked List](../reverse-linked-list/) — #206
- [Middle of the Linked List](../middle-of-the-linked-list/) — #876
- [Linked List Cycle](../linked-list-cycle/) — #141
