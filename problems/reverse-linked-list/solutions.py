"""
Reverse Linked List — LeetCode #206 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from iterative to recursive to stack-based.
"""

from typing import Optional


# ==============================================================================
# ListNode Definition
# ==============================================================================

class ListNode:
    """Singly linked list node used by LeetCode linked list problems."""
    def __init__(self, val: int = 0, next: 'ListNode | None' = None):
        self.val = val
        self.next = next


# ==============================================================================
# Approach 1: Iterative with Previous Pointer (Optimal)
# ==============================================================================
# Time:  O(n) — each node is visited exactly once
# Space: O(1) — only three pointer variables regardless of list length

class IterativeSolution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None   # will become the new head after full traversal
        cur = head     # current node being processed

        while cur:
            temp = cur.next   # save next node before overwriting the link
            cur.next = prev   # reverse the pointer to point backward
            prev = cur        # advance prev to the current node
            cur = temp        # advance cur to the saved next node

        return prev  # prev is now the head of the reversed list


# ==============================================================================
# Approach 2: Recursive
# ==============================================================================
# Time:  O(n) — one recursive call per node
# Space: O(n) — recursion stack depth equals the number of nodes

class RecursiveSolution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Base case: empty list or single node is already reversed
        if not head or not head.next:
            return head

        # Recursively reverse everything after head
        new_head = self.reverseList(head.next)

        # head.next is the tail of the reversed sublist;
        # make it point back to head to complete the reversal
        head.next.next = head
        head.next = None  # head becomes the new tail, so clear its forward link

        return new_head  # new_head stays the same through every return


# ==============================================================================
# Approach 3: Using a Stack
# ==============================================================================
# Time:  O(n) — one pass to push, one pass to pop and relink
# Space: O(n) — the stack stores all n nodes

class StackSolution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        # Push every node onto the stack (first node at bottom, last at top)
        stack = []
        node = head
        while node:
            stack.append(node)
            node = node.next

        # Pop nodes off — they come out in reverse order
        new_head = stack.pop()       # the old tail becomes the new head
        current = new_head

        while stack:
            current.next = stack.pop()  # link current to the next popped node
            current = current.next

        current.next = None  # terminate the list (old head is now the tail)

        return new_head


# ==============================================================================
# LeetCode submission (uses the optimal iterative approach)
# ==============================================================================

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head
        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
        return prev
