"""
Copy List with Random Pointer — LeetCode #138 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches, progressing from hash map to optimal space.
"""

from typing import Optional


# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


# ==============================================================================
# Approach 1: Hash Map — Two-Pass (Baseline)
# ==============================================================================
# Time:  O(n) — two linear passes through the list
# Space: O(n) — hash map storing n original-to-clone mappings

class HashMapSolution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        # Map each original node to its clone (identity-based, not value-based)
        old_to_new = {}

        # Pass 1: create a clone for every original node
        current = head
        while current:
            old_to_new[current] = Node(current.val)
            current = current.next

        # Pass 2: wire up next and random pointers using the mapping
        current = head
        while current:
            clone = old_to_new[current]
            # .get() returns None if the key is None, handling tail and null random
            clone.next = old_to_new.get(current.next)
            clone.random = old_to_new.get(current.random)
            current = current.next

        # The clone of the original head is the head of the new list
        return old_to_new[head]


# ==============================================================================
# Approach 2: Interleaving Nodes (Optimal Space)
# ==============================================================================
# Time:  O(n) — three linear passes through the list
# Space: O(1) — no hash map; clones are embedded in the original list structure

class InterleavingSolution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        # ---- Step 1: Interleave clones into the original list ----
        # Transform: A -> B -> C  into  A -> A' -> B -> B' -> C -> C'
        current = head
        while current:
            clone = Node(current.val)
            clone.next = current.next   # clone takes original's next
            current.next = clone        # original now points to its clone
            current = clone.next        # jump to the next original node

        # ---- Step 2: Wire random pointers for clone nodes ----
        # For each original node, its clone is original.next.
        # The clone of original.random is original.random.next.
        current = head
        while current:
            clone = current.next
            if current.random:
                # The clone of the random target sits right after it
                clone.random = current.random.next
            else:
                clone.random = None
            current = clone.next  # advance to next original

        # ---- Step 3: Separate interleaved list into two independent lists ----
        clone_head = head.next          # save clone list head before separation
        current = head
        while current:
            clone = current.next
            current.next = clone.next             # restore original's next pointer
            if clone.next:
                clone.next = clone.next.next      # wire clone to the next clone
            current = current.next                # advance in original list

        return clone_head


# ==============================================================================
# LeetCode submission (uses the hash map approach for clarity)
# ==============================================================================

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        old_to_new = {}

        current = head
        while current:
            old_to_new[current] = Node(current.val)
            current = current.next

        current = head
        while current:
            clone = old_to_new[current]
            clone.next = old_to_new.get(current.next)
            clone.random = old_to_new.get(current.random)
            current = current.next

        return old_to_new[head]
