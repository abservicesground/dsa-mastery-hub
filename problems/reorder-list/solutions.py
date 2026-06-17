"""
Reorder List — LeetCode #143 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: a brute force array-based method and
the optimal find-middle + reverse + merge technique.

Given a linked list L0 -> L1 -> ... -> Ln, reorder it to:
L0 -> Ln -> L1 -> Ln-1 -> L2 -> Ln-2 -> ...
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
# Approach 1: Brute Force (Store Nodes in Array)
# ==============================================================================
# Time:  O(n) — one pass to collect nodes, one pass to relink
# Space: O(n) — array stores references to all n nodes

class BruteForceSolution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Collect all node references into an array for random access
        nodes = []
        current = head
        while current:
            nodes.append(current)
            current = current.next

        left = 0                    # pointer starting from the front
        right = len(nodes) - 1      # pointer starting from the back

        while left < right:
            nodes[left].next = nodes[right]   # front node -> back node
            left += 1
            if left == right:
                break  # pointers met in the middle — stop before crossing
            nodes[right].next = nodes[left]   # back node -> next front node
            right -= 1

        nodes[left].next = None  # terminate the reordered list


# ==============================================================================
# Approach 2: Find Middle + Reverse Second Half + Merge (Optimal)
# ==============================================================================
# Time:  O(n) — three sequential O(n/2) passes
# Space: O(1) — all operations use a constant number of pointer variables

class FindMiddleReverseMergeSolution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        # --- Step 1: Find the middle using slow/fast pointers ---
        # After this loop, slow points to the last node of the first half.
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next          # slow advances by 1
            fast = fast.next.next     # fast advances by 2

        # --- Step 2: Split the list and reverse the second half ---
        second_half = slow.next       # head of the second half
        slow.next = None              # terminate the first half

        # Standard iterative linked list reversal
        prev = None
        current = second_half
        while current:
            temp = current.next       # save next node before overwriting
            current.next = prev       # reverse the pointer
            prev = current            # advance prev
            current = temp            # advance current
        second_half = prev            # prev is now the head of the reversed second half

        # --- Step 3: Merge the two halves alternately ---
        first = head
        second = second_half
        while second:
            first_next = first.next   # save next pointers before relinking
            second_next = second.next

            first.next = second       # interleave: first -> second
            second.next = first_next  # second -> next original first-half node

            first = first_next        # advance both pointers
            second = second_next


# ==============================================================================
# LeetCode submission (uses the optimal find-middle + reverse + merge approach)
# ==============================================================================

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        # Find the middle
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse the second half
        second_half = slow.next
        slow.next = None
        prev = None
        current = second_half
        while current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        second_half = prev

        # Merge alternately
        first = head
        second = second_half
        while second:
            first_next = first.next
            second_next = second.next
            first.next = second
            second.next = first_next
            first = first_next
            second = second_next
