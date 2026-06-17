"""
Remove Nth Node From End of List — LeetCode #19 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: two-pass counting and one-pass two pointers with a dummy node.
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
# Approach 1: Two-Pass (Count Then Remove)
# ==============================================================================
# Time:  O(n) — two passes through the list (at most 2L visits)
# Space: O(1) — only a counter and a pointer variable

class TwoPassSolution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # First pass: count the total number of nodes
        length = 0
        node = head
        while node:
            length += 1
            node = node.next

        # Edge case: if n equals the length, we are removing the head
        if n == length:
            return head.next  # skip the current head entirely

        # Second pass: walk to the node just before the target
        target_index = length - n  # 0-indexed position of the node to remove
        node = head
        for _ in range(target_index - 1):
            node = node.next

        # Bypass the target node by linking over it
        node.next = node.next.next

        return head


# ==============================================================================
# Approach 2: One-Pass Two Pointers with Dummy Node (Optimal)
# ==============================================================================
# Time:  O(n) — single pass; ahead pointer visits each node once
# Space: O(1) — two pointers and one dummy node

class TwoPointerSolution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)  # dummy node sits before head
        ahead = dummy              # ahead pointer will lead by n+1 steps
        behind = dummy             # behind pointer will land just before the target

        # Advance ahead by n+1 steps so the gap between ahead and behind is n
        for _ in range(n + 1):
            ahead = ahead.next

        # Move both pointers forward until ahead reaches the end
        while ahead:
            ahead = ahead.next
            behind = behind.next

        # behind now points to the node just before the target; skip over it
        behind.next = behind.next.next

        return dummy.next  # dummy.next is the real head (handles head-removal)


# ==============================================================================
# LeetCode submission (uses the optimal two-pointer approach)
# ==============================================================================

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        ahead = dummy
        behind = dummy
        for _ in range(n + 1):
            ahead = ahead.next
        while ahead:
            ahead = ahead.next
            behind = behind.next
        behind.next = behind.next.next
        return dummy.next
