# Remove Nth Node From End of List

**LeetCode #19** | Medium | Linked List, Two Pointers

## Problem Statement

Given the `head` of a singly linked list, remove the **nth node from the end** of the list and return the updated head.

The list is 1-indexed from the end: the last node is the 1st from the end, the second-to-last is the 2nd, and so on. You are guaranteed that `n` is always valid (i.e., there are at least `n` nodes in the list).

**Constraints:**
- `1 <= sz <= 30` (number of nodes)
- `0 <= Node.val <= 100`
- `1 <= n <= sz`

---

## Examples

### Example 1

**Input:** `head = [1, 2, 3, 4, 5]`, `n = 2`
**Output:** `[1, 2, 3, 5]`

**Trace:**
- List: `1 -> 2 -> 3 -> 4 -> 5 -> None`
- The 2nd node from the end is `4`.
- Remove `4` by linking node `3` directly to node `5`.
- Result: `1 -> 2 -> 3 -> 5 -> None`

### Example 2

**Input:** `head = [1]`, `n = 1`
**Output:** `[]`

**Trace:**
- List: `1 -> None`
- The 1st node from the end is `1` (the only node).
- Remove it. The list is now empty.
- Result: `None`

### Example 3

**Input:** `head = [1, 2]`, `n = 1`
**Output:** `[1]`

**Trace:**
- List: `1 -> 2 -> None`
- The 1st node from the end is `2`.
- Remove `2` by setting node `1`'s next to `None`.
- Result: `1 -> None`

### Example 4

**Input:** `head = [1, 2]`, `n = 2`
**Output:** `[2]`

**Trace:**
- List: `1 -> 2 -> None`
- The 2nd node from the end is `1` (the head itself).
- Remove the head. The new head is `2`.
- Result: `2 -> None`

---

## Solutions

### Approach 1 — Two-Pass (Count Then Remove)

**Intuition**

The simplest way to find the nth node from the end is to first figure out the total length of the list. Once we know the length `L`, the nth node from the end is the `(L - n)`th node from the beginning (0-indexed). We make a second pass to reach the node just before it and splice it out.

**Algorithm**

1. Traverse the entire list to compute its length `L`.
2. If `n == L`, the node to remove is the head itself. Return `head.next`.
3. Otherwise, traverse `L - n - 1` steps from `head` to reach the node just before the target.
4. Set that node's `next` to `next.next`, skipping over the target node.
5. Return `head`.

**Code**

```python
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # First pass: count total nodes
        length = 0
        node = head
        while node:
            length += 1
            node = node.next

        # Edge case: removing the head node
        if n == length:
            return head.next

        # Second pass: advance to the node just before the target
        target_index = length - n  # 0-indexed position of node to remove
        node = head
        for _ in range(target_index - 1):
            node = node.next

        # Skip over the target node
        node.next = node.next.next

        return head
```

**Complexity**

- **Time: O(n)** — Two passes through the list (at most 2L node visits total).
- **Space: O(1)** — Only a counter and a pointer variable are used.

**When to use this approach**

- **Best when:** You want a straightforward, easy-to-understand solution. The logic is simple — count, compute position, walk, remove.
- **Avoid when:** You want a single-pass solution (e.g., if the list is provided as a stream). The two-pointer approach below handles this in one pass.

---

### Approach 2 — One-Pass Two Pointers with Dummy Node

**Intuition**

Instead of counting all nodes, use two pointers spaced exactly `n` nodes apart. When the ahead pointer reaches the end of the list, the behind pointer is sitting right before the node we need to remove. A **dummy node** placed before `head` eliminates the special case of removing the head itself — the behind pointer can always safely point to the node before the target.

**Algorithm**

1. Create a `dummy` node with `dummy.next = head`. This ensures we have a valid "previous node" even when removing the head.
2. Set both `ahead` and `behind` to `dummy`.
3. Advance `ahead` by `n + 1` steps. This creates a gap of `n` nodes between `ahead` and `behind`.
4. Move both `ahead` and `behind` forward one step at a time until `ahead` is `None`.
5. Now `behind` points to the node just before the target. Set `behind.next = behind.next.next` to remove the target.
6. Return `dummy.next` (which is the potentially updated head).

**Code**

```python
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)  # dummy sits before head
        ahead = dummy
        behind = dummy

        # Advance ahead by n + 1 steps to create the gap
        for _ in range(n + 1):
            ahead = ahead.next

        # Move both pointers until ahead falls off the end
        while ahead:
            ahead = ahead.next
            behind = behind.next

        # behind is now just before the target node; skip over it
        behind.next = behind.next.next

        return dummy.next  # return the real head (handles head-removal case)
```

**Complexity**

- **Time: O(n)** — A single pass through the list. The ahead pointer visits every node once.
- **Space: O(1)** — Only two pointers and one dummy node are used.

**When to use this approach**

- **Best when:** You want an optimal single-pass solution. This is the interview-preferred approach — it demonstrates the two-pointer sliding window technique and elegantly handles edge cases with the dummy node.
- **Avoid when:** Rarely avoided. The two-pass approach may be easier to explain to someone learning linked lists for the first time, but this approach is strictly better in practice.

---

## Approach Comparison

| Approach | Time | Space | Passes | Handles Head Removal |
|---|---|---|---|---|
| Two-Pass (count then remove) | O(n) | O(1) | 2 | Explicit check needed |
| One-Pass Two Pointers + Dummy | O(n) | O(1) | 1 | Automatic via dummy node |

---

## Key Takeaway

The **dummy node + two pointers** pattern is a powerful linked list technique. The dummy node eliminates the special case of removing the head, and the fixed-gap two-pointer approach converts "nth from the end" into a simple end-of-list detection problem. This same gap technique appears in many linked list problems — finding the middle node (fast/slow pointers), detecting cycles, and splitting lists. The core insight is: if two pointers maintain a fixed distance and one reaches a boundary, the other is at a known relative position.

---

## Related Problems

- **[206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)** — Fundamental pointer redirection pattern for linked lists.
- **[876. Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/)** — Two-pointer (fast/slow) technique to find the middle without counting.
- **[141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)** — Two-pointer cycle detection using the same gap/speed idea.
- **[2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)** — Linked list traversal with dummy node for clean head handling.
- **[61. Rotate List](https://leetcode.com/problems/rotate-list/)** — Another problem where counting from the end and pointer manipulation are key.
