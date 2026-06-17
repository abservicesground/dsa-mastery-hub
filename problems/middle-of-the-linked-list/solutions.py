# ============================================================
# Problem: Middle of the Linked List (LeetCode #876)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# --- Approach 1: Slow and Fast Pointers ---
# Time: O(n) | Space: O(1)
class SlowFastSolution:
    def middleNode(self, head: ListNode) -> ListNode:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow


# --- Approach 2: Count Then Traverse ---
# Time: O(n) two passes | Space: O(1)
class CountSolution:
    def middleNode(self, head: ListNode) -> ListNode:
        # First pass: count nodes
        count = 0
        node = head
        while node:
            count += 1
            node = node.next
        # Second pass: go to middle
        node = head
        for _ in range(count // 2):
            node = node.next
        return node


# --- LeetCode Submission ---
class Solution:
    def middleNode(self, head: ListNode) -> ListNode:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
