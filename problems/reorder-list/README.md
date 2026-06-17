# Reorder List

**LeetCode #143** | Medium | Linked List, Two Pointers

## Problem Statement

Given the `head` of a singly linked list arranged as:

`L0 -> L1 -> ... -> Ln-1 -> Ln`

Reorder it to:

`L0 -> Ln -> L1 -> Ln-1 -> L2 -> Ln-2 -> ...`

You must do this **in-place** without modifying the values in the list's nodes — only the node links may be changed.

**Constraints:**
- `1 <= number of nodes <= 5 * 10^4`
- `1 <= Node.val <= 1000`

---

## Examples

### Example 1

**Input:** `head = [1, 2, 3, 4]`
**Output:** `[1, 4, 2, 3]`

**Trace:**
- Original list: `1 -> 2 -> 3 -> 4`
- Interleave from both ends:
  - Take node 0 (value 1), then node 3 (value 4)
  - Take node 1 (value 2), then node 2 (value 3)
- Result: `1 -> 4 -> 2 -> 3`

### Example 2

**Input:** `head = [1, 2, 3, 4, 5]`
**Output:** `[1, 5, 2, 4, 3]`

**Trace:**
- Original list: `1 -> 2 -> 3 -> 4 -> 5`
- Interleave from both ends:
  - Take node 0 (value 1), then node 4 (value 5)
  - Take node 1 (value 2), then node 3 (value 4)
  - Take node 2 (value 3) — middle element, placed last
- Result: `1 -> 5 -> 2 -> 4 -> 3`

### Example 3

**Input:** `head = [1]`
**Output:** `[1]`

**Trace:**
- Only one node exists, so the list is already in the correct order.

---

## Solutions

### Approach 1 — Brute Force (Store Nodes in Array)

**Intuition**

If we had random access to nodes (like an array), the reordering would be straightforward: take the first element, then the last, then the second, then the second-to-last, and so on. We can achieve this by copying all node references into an array, then using two pointers (one from the start, one from the end) to rebuild the list in the desired order.

**Algorithm**

1. Traverse the linked list and store every node reference in an array.
2. Initialize two pointers: `left = 0` and `right = len(nodes) - 1`.
3. While `left < right`:
   - Point `nodes[left].next` to `nodes[right]`.
   - Increment `left`. If `left == right`, break (we have met in the middle).
   - Point `nodes[right].next` to `nodes[left]`.
   - Decrement `right`.
4. Set the last node's `next` to `None` to terminate the list.

**Code**

```python
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Collect all nodes into an array for random access
        nodes = []
        current = head
        while current:
            nodes.append(current)
            current = current.next

        left = 0
        right = len(nodes) - 1

        while left < right:
            nodes[left].next = nodes[right]   # front node points to back node
            left += 1
            if left == right:
                break  # pointers have met — stop before crossing
            nodes[right].next = nodes[left]   # back node points to next front node
            right -= 1

        nodes[left].next = None  # terminate the reordered list
```

**Complexity**

- **Time: O(n)** — One pass to build the array, one pass to relink nodes.
- **Space: O(n)** — The array stores references to all n nodes.

**When to use this approach**

- **Best when:** You need a quick, easy-to-understand solution and space is not a concern. The two-pointer indexing on an array is very intuitive.
- **Avoid when:** The interviewer asks for O(1) space, or the list is extremely large and memory is constrained.

---

### Approach 2 — Find Middle + Reverse Second Half + Merge (Optimal)

**Intuition**

This approach uses three classic linked list techniques in sequence:

1. **Find the middle** using the slow/fast pointer technique — slow moves one step, fast moves two. When fast reaches the end, slow is at the midpoint.
2. **Reverse the second half** of the list in-place using the standard iterative reversal (prev/cur/temp dance).
3. **Merge the two halves alternately** — take one node from the first half, then one from the reversed second half, alternating until done.

This achieves O(1) extra space because all operations modify pointers in-place.

**Algorithm**

1. **Find middle:** Initialize `slow = head` and `fast = head.next`. Advance `slow` by 1 and `fast` by 2 until `fast` or `fast.next` is `None`. Now `slow` points to the end of the first half.
2. **Split and reverse:** Set `second_half = slow.next`, then `slow.next = None` to disconnect the two halves. Reverse `second_half` using the iterative prev/cur technique.
3. **Merge:** Alternate nodes from the first half and the reversed second half. For each pair, save the next pointers, link `first.next = second` and `second.next = first_next`, then advance both pointers.

**Code**

```python
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        # Step 1: Find the middle of the list (slow ends at last node of first half)
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Step 2: Split the list and reverse the second half
        second_half = slow.next
        slow.next = None  # terminate the first half

        prev = None
        current = second_half
        while current:
            temp = current.next       # save the next node
            current.next = prev       # reverse the pointer
            prev = current            # advance prev
            current = temp            # advance current
        second_half = prev            # prev is now the head of the reversed second half

        # Step 3: Merge the two halves alternately
        first = head
        second = second_half
        while second:
            first_next = first.next   # save next pointers before overwriting
            second_next = second.next

            first.next = second       # interleave: first -> second
            second.next = first_next  # second -> next node from first half

            first = first_next        # advance both pointers
            second = second_next
```

**Complexity**

- **Time: O(n)** — Finding the middle takes O(n/2), reversing takes O(n/2), merging takes O(n/2). Total: O(n).
- **Space: O(1)** — All operations use a constant number of pointer variables.

**When to use this approach**

- **Best when:** You need the optimal solution. This is the interview standard — it demonstrates mastery of three fundamental linked list operations in one problem.
- **Avoid when:** Rarely avoided; this is the go-to approach. The brute force array method is only preferable for quick prototyping.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Brute Force (array + two pointers) | O(n) | O(n) | Quick implementation, conceptual clarity |
| Find Middle + Reverse + Merge | O(n) | O(1) | Optimal solution, interview default |

---

## Key Takeaway

Reorder List is a showcase problem for the **slow/fast + reverse + merge triplet pattern**. These three techniques — finding the middle with two pointers, reversing a linked list in-place, and merging two lists — are fundamental building blocks that combine to solve problems that initially seem to require random access. Whenever a linked list problem asks you to rearrange nodes based on their position from both ends, think of this three-step approach. Mastering each piece individually (they appear in LeetCode #876, #206, and #21 respectively) makes this problem straightforward to compose.

---

## Related Problems

- **[234. Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/)** — Uses the same find-middle + reverse-second-half pattern, then compares the two halves.
- **[876. Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/)** — The slow/fast pointer technique used in Step 1.
- **[206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)** — The in-place reversal technique used in Step 2.
- **[21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)** — The alternate-merge technique used in Step 3.
- **[2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)** — Another problem requiring simultaneous traversal of two linked lists.
- **[61. Rotate List](https://leetcode.com/problems/rotate-list/)** — Rearranges a linked list by finding a split point and reconnecting.
