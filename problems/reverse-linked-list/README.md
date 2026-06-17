# Reverse Linked List

**LeetCode #206** | Easy | Linked List, Recursion

## Problem Statement

Given the `head` of a singly linked list, reverse the list and return the new head (which was the original tail).

Each node contains an integer value and a `next` pointer to the following node (or `None` for the last node). Reversing means every node's `next` pointer should point to the node that previously preceded it, and the original head becomes the new tail.

**Constraints:**
- `0 <= number of nodes <= 5000`
- `-5000 <= Node.val <= 5000`

---

## Examples

### Example 1

**Input:** `head = [1, 2, 3, 4, 5]`
**Output:** `[5, 4, 3, 2, 1]`

**Trace:**
- Start: `1 -> 2 -> 3 -> 4 -> 5 -> None`
- Reverse pointer of node 1: `None <- 1   2 -> 3 -> 4 -> 5 -> None`
- Reverse pointer of node 2: `None <- 1 <- 2   3 -> 4 -> 5 -> None`
- Reverse pointer of node 3: `None <- 1 <- 2 <- 3   4 -> 5 -> None`
- Reverse pointer of node 4: `None <- 1 <- 2 <- 3 <- 4   5 -> None`
- Reverse pointer of node 5: `None <- 1 <- 2 <- 3 <- 4 <- 5`
- Return node 5 as the new head.

### Example 2

**Input:** `head = [1, 2]`
**Output:** `[2, 1]`

**Trace:**
- Start: `1 -> 2 -> None`
- Reverse pointer of node 1: `None <- 1   2 -> None`
- Reverse pointer of node 2: `None <- 1 <- 2`
- Return node 2 as the new head.

### Example 3

**Input:** `head = []`
**Output:** `[]`

**Trace:**
- The list is empty (`head` is `None`).
- Return `None` immediately.

---

## Solutions

### Approach 1 — Iterative with Previous Pointer

**Intuition**

Walk through the list one node at a time, and at each step redirect the current node's `next` pointer to point backward (to the previous node instead of the next). We need three pointers to do this safely: `prev` (the already-reversed portion), `cur` (the node we are about to reverse), and `temp` (a saved reference to `cur.next` so we don't lose the rest of the list when we overwrite `cur.next`).

**Algorithm**

1. Initialize `prev = None` and `cur = head`.
2. While `cur` is not `None`:
   - Save `cur.next` in `temp` (so we can advance after redirecting the pointer).
   - Set `cur.next = prev` (reverse the link).
   - Move `prev` forward to `cur`.
   - Move `cur` forward to `temp`.
3. When the loop ends, `cur` is `None` and `prev` points to the last node visited — the new head. Return `prev`.

**Code**

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head

        while cur:
            temp = cur.next   # save the next node before we overwrite the link
            cur.next = prev   # reverse the pointer
            prev = cur        # advance prev to current node
            cur = temp        # advance cur to the saved next node

        return prev  # prev is now the new head of the reversed list
```

**Complexity**

- **Time: O(n)** — Each node is visited exactly once during the single traversal.
- **Space: O(1)** — Only three pointer variables are used regardless of list length.

**When to use this approach**

- **Best when:** You want the most efficient solution. This is the interview default — simple, constant space, and easy to reason about correctness.
- **Avoid when:** Rarely avoided; this is the standard approach. Consider recursion only when the problem naturally extends to recursive subproblems (e.g., reversing in groups).

---

### Approach 2 — Recursive

**Intuition**

Think of the problem recursively: to reverse a list, first reverse everything after the head, then fix the head's relationship with its neighbor. After the recursive call, `head.next` still points to the last node of the (now reversed) sublist. We make that last node point back to `head`, and set `head.next = None` to mark it as the new tail.

**Algorithm**

1. Base case: if `head` is `None` or `head.next` is `None`, the list has zero or one node — it is already reversed. Return `head`.
2. Recursively reverse `head.next` onward. The result, `new_head`, is the head of the fully reversed sublist.
3. `head.next` still references the last node of the reversed sublist. Set `head.next.next = head` to make that node point back to `head`.
4. Set `head.next = None` so `head` becomes the new tail.
5. Return `new_head` (it stays the same through every recursive return).

**Code**

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Base case: empty list or single node
        if not head or not head.next:
            return head

        # Reverse the sublist starting from head.next
        new_head = self.reverseList(head.next)

        # head.next is now the tail of the reversed sublist;
        # make it point back to head
        head.next.next = head
        head.next = None  # head is now the new tail

        return new_head  # propagate the new head all the way up
```

**Complexity**

- **Time: O(n)** — Each node triggers exactly one recursive call, so n calls total.
- **Space: O(n)** — The recursion stack holds one frame per node, so stack depth equals the list length.

**When to use this approach**

- **Best when:** The problem is part of a larger recursive pattern (e.g., reverse nodes in k-groups, or you are already deep in a recursive tree traversal). Also useful for building intuition about linked list recursion.
- **Avoid when:** The list can be very long (up to 5000 nodes here, which is fine, but for lists of 10^5+ nodes the stack can overflow). The iterative approach uses O(1) space.

---

### Approach 3 — Using a Stack

**Intuition**

A stack naturally reverses order: push elements on in forward order, pop them off in reverse. We can push every node onto a stack, then pop them off one by one, linking each popped node to the next. This is conceptually simple and easy to visualize, though it uses extra space.

**Algorithm**

1. If `head` is `None`, return `None`.
2. Traverse the list, pushing every node onto a stack.
3. The top of the stack is the new head. Pop it and set it as `new_head`.
4. Starting from `new_head`, keep popping nodes and linking them: `current.next = stack.pop()`, then advance `current`.
5. After all nodes are popped, set the last node's `next` to `None` to terminate the list.
6. Return `new_head`.

**Code**

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        # Push all nodes onto the stack
        stack = []
        node = head
        while node:
            stack.append(node)
            node = node.next

        # Pop nodes to build the reversed list
        new_head = stack.pop()
        current = new_head

        while stack:
            current.next = stack.pop()  # link to the next popped node
            current = current.next

        current.next = None  # terminate the reversed list

        return new_head
```

**Complexity**

- **Time: O(n)** — One pass to push all nodes, one pass to pop and relink them.
- **Space: O(n)** — The stack stores all n nodes.

**When to use this approach**

- **Best when:** You want a straightforward, easy-to-understand solution and space is not a concern. Useful for quick prototyping or when you need to verify correctness of another approach.
- **Avoid when:** Space efficiency matters. Both the iterative O(1) approach and this stack approach run in O(n) time, but the stack adds O(n) overhead for no time benefit.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Iterative (prev pointer) | O(n) | O(1) | General case, interview default |
| Recursive | O(n) | O(n) | Recursive subproblem patterns, learning |
| Stack | O(n) | O(n) | Quick prototyping, conceptual clarity |

---

## Key Takeaway

Reversing a linked list is the fundamental **pointer redirection** pattern: at each node, save the forward link, redirect the pointer backward, then advance. Mastering this three-variable dance (`prev`, `cur`, `temp`) is essential because it appears as a building block in many harder problems — reversing sublists, detecting palindromes, reordering lists, and reversing in k-groups. The iterative O(1)-space version is the one to internalize; the recursive version builds intuition for how linked list recursion propagates results back through return values.

---

## Related Problems

- **[92. Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/)** — Reverse only the sublist between positions `left` and `right`, requiring careful pointer management at the boundaries.
- **[25. Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/)** — Reverse the list in groups of k, combining the reversal technique with group-size counting.
- **[234. Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/)** — Reverse the second half of the list and compare with the first half.
- **[143. Reorder List](https://leetcode.com/problems/reorder-list/)** — Split, reverse the second half, then merge alternately — uses reversal as a core step.
- **[24. Swap Nodes in Pairs](https://leetcode.com/problems/swap-nodes-in-pairs/)** — A special case of k-group reversal with k=2.
