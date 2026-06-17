# ============================================================
# Problem: Palindrome Linked List (LeetCode #234)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# --- Approach 1: Reverse Second Half ---
# Time: O(n) | Space: O(1)
class ReverseHalfSolution:
    def isPalindrome(self, head: ListNode) -> bool:
        # Find middle
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse second half
        prev = None
        while slow:
            slow.next, prev, slow = prev, slow, slow.next

        # Compare both halves
        while prev:
            if head.val != prev.val:
                return False
            head = head.next
            prev = prev.next
        return True


# --- LeetCode Submission ---
class Solution:
    def isPalindrome(self, head: ListNode) -> bool:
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
