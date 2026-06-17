# Merge Two Sorted Lists

**LeetCode #21** | Easy | Linked List, Recursion

## Problem Statement

Given the heads of two sorted linked lists `list1` and `list2`, merge them into a single sorted linked list built by splicing together the nodes from the two input lists. Return the head of the merged list.

**Constraints:**
- The number of nodes in each list is in the range `[0, 50]`.
- `-100 <= Node.val <= 100`
- Both `list1` and `list2` are sorted in **non-decreasing** order.

---

## Examples

### Example 1

**Input:** `list1 = [1, 2, 4]`, `list2 = [1, 3, 4]`
**Output:** `[1, 1, 2, 3, 4, 4]`

**Trace:**
- Create a dummy node `d` and a pointer `cur` starting at `d`.
- Compare `1` vs `1`: equal, take from `list2`. Merged so far: `d -> 1`. Advance `list2` to `3`, `cur` to the `1` we just attached.
- Compare `1` vs `3`: `1 < 3`, take from `list1`. Merged: `d -> 1 -> 1`. Advance `list1` to `2`.
- Compare `2` vs `3`: `2 < 3`, take from `list1`. Merged: `d -> 1 -> 1 -> 2`. Advance `list1` to `4`.
- Compare `4` vs `3`: `4 >= 3`, take from `list2`. Merged: `d -> 1 -> 1 -> 2 -> 3`. Advance `list2` to `4`.
- Compare `4` vs `4`: equal, take from `list2`. Merged: `d -> 1 -> 1 -> 2 -> 3 -> 4`. `list2` is now exhausted.
- Append remaining `list1` node `4`. Final: `d -> 1 -> 1 -> 2 -> 3 -> 4 -> 4`.
- Return `d.next` = `[1, 1, 2, 3, 4, 4]`.

### Example 2

**Input:** `list1 = []`, `list2 = []`
**Output:** `[]`

**Trace:**
- Both lists are empty. The while loop never executes.
- `cur.next` is set to `None` (since both are `None`).
- Return `d.next` = `None`, representing an empty list.

### Example 3

**Input:** `list1 = []`, `list2 = [0]`
**Output:** `[0]`

**Trace:**
- `list1` is empty, so the while loop never executes.
- `cur.next` is set to `list2` (the remaining node `0`).
- Return `d.next` = `[0]`.

---

## Solutions

### Approach 1 — Iterative with Dummy Node

**Intuition**

Use a dummy head node to simplify edge cases (empty lists, which list provides the first node). Walk both lists simultaneously, always attaching the smaller-valued node to the merged list. When one list is exhausted, append the remainder of the other list directly — no need to copy node by node, since the remaining segment is already sorted.

**Algorithm**

1. Create a dummy node `d` and set `cur = d`. The dummy avoids special-casing the head of the result.
2. While both `list1` and `list2` are non-null:
   - If `list1.val < list2.val`, attach `list1` to `cur.next`, advance `cur` to `list1`, and move `list1` forward.
   - Otherwise, attach `list2` to `cur.next`, advance `cur` to `list2`, and move `list2` forward.
3. After the loop, exactly one list may still have nodes. Set `cur.next` to whichever list is non-null (or `None` if both are exhausted).
4. Return `d.next` (the real head, skipping the dummy).

**Code**

```python
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        cur = dummy

        while list1 and list2:
            if list1.val < list2.val:
                cur.next = list1
                cur = list1
                list1 = list1.next
            else:
                cur.next = list2
                cur = list2
                list2 = list2.next

        cur.next = list1 if list1 else list2
        return dummy.next
```

**Complexity**

- **Time: O(n + m)** — Each node from both lists is visited exactly once, where `n` and `m` are the lengths of `list1` and `list2`.
- **Space: O(1)** — Only a fixed number of pointers are used. No new nodes are created; existing nodes are re-linked in place.

**When to use this approach**

- **Best when:** You want a straightforward, constant-space solution. This is the standard interview answer and handles all edge cases cleanly with the dummy node trick.
- **Avoid when:** You specifically need practice with recursion or the problem asks for a recursive solution.

---

### Approach 2 — Recursive

**Intuition**

The merge operation has a natural recursive structure: to merge two sorted lists, pick the smaller head, then recursively merge the rest. The base case is when either list is empty — just return the other. Each recursive call reduces the total number of remaining nodes by one, so the recursion always terminates.

**Algorithm**

1. **Base cases:** If `list1` is `None`, return `list2`. If `list2` is `None`, return `list1`.
2. Compare the head values:
   - If `list1.val <= list2.val`, set `list1.next` to the result of recursively merging `list1.next` with `list2`. Return `list1`.
   - Otherwise, set `list2.next` to the result of recursively merging `list1` with `list2.next`. Return `list2`.

**Code**

```python
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1

        if list1.val <= list2.val:
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1
        else:
            list2.next = self.mergeTwoLists(list1, list2.next)
            return list2
```

**Complexity**

- **Time: O(n + m)** — Each recursive call processes one node, and there are `n + m` nodes total.
- **Space: O(n + m)** — The recursion stack grows to depth `n + m` in the worst case (e.g., when elements alternate between the two lists).

**When to use this approach**

- **Best when:** The lists are short (no stack overflow risk) and you want clean, expressive code. Also useful for demonstrating recursive thinking in interviews.
- **Avoid when:** The lists could be very long (tens of thousands of nodes), since the recursion depth may exceed the call stack limit. The iterative approach is safer for large inputs.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Iterative with Dummy Node | O(n + m) | O(1) | General case, large lists, interview default |
| Recursive | O(n + m) | O(n + m) | Short lists, elegant code, recursion practice |

---

## Key Takeaway

Merge Two Sorted Lists is the foundational building block for **merge sort** on linked lists and many divide-and-conquer problems. The dummy node technique eliminates head-insertion edge cases and is reusable across linked list problems (e.g., partitioning, removing duplicates). Recognizing that the iterative and recursive approaches share identical logic — compare heads, attach smaller, advance — but differ only in how they manage state (explicit pointer vs. call stack) deepens your understanding of the relationship between iteration and recursion.

---

## Related Problems

- **[23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)** — Generalizes to k lists using a min-heap or divide-and-conquer pairwise merging.
- **[88. Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/)** — Same idea applied to arrays, merging in-place from the back.
- **[148. Sort List](https://leetcode.com/problems/sort-list/)** — Uses merge sort on a linked list, with this problem's merge as a subroutine.
- **[2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)** — Another two-pointer linked list traversal with a dummy node.
- **[86. Partition List](https://leetcode.com/problems/partition-list/)** — Uses the dummy node pattern to split and rejoin a linked list.
