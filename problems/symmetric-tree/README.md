# Symmetric Tree (LeetCode #101)

## Problem Statement

Given the root of a binary tree, check whether it is a mirror of itself (symmetric around its center). A tree is symmetric if the left subtree is a mirror reflection of the right subtree.

**Constraints:** Number of nodes is in range [1, 1000], -100 ≤ Node.val ≤ 100.

## Examples

**Example 1:** `root = [1,2,2,3,4,4,3]` → `true`
The tree mirrors perfectly: left child's left matches right child's right, and left child's right matches right child's left.

**Example 2:** `root = [1,2,2,null,3,null,3]` → `false`
Both right children are 3 but they should be on opposite sides to be symmetric.

## Solutions

### Approach 1 — Recursive

**Intuition:** Two subtrees are mirrors if their roots have the same value, the left subtree of one is a mirror of the right subtree of the other, and vice versa. Define a helper that checks whether two nodes are mirrors.

**Algorithm:**
1. Define `is_mirror(left, right)`.
2. Base cases: both None → true; one None → false; different values → false.
3. Recurse: `is_mirror(left.left, right.right) and is_mirror(left.right, right.left)`.
4. Call `is_mirror(root.left, root.right)`.

**Code:**
```python
def isSymmetric(self, root):
    def is_mirror(left, right):
        if not left and not right:
            return True
        if not left or not right:
            return False
        return (left.val == right.val
                and is_mirror(left.left, right.right)
                and is_mirror(left.right, right.left))
    return is_mirror(root.left, root.right)
```

**Complexity:**
- Time: O(n) — visits each node once.
- Space: O(h) — recursion stack, where h is the tree height (O(n) worst case for skewed trees).

**When to use this approach:**
- Best when: The tree is balanced (stack depth is O(log n)).
- Avoid when: The tree could be very deep and stack overflow is a concern.

### Approach 2 — Iterative BFS

**Intuition:** Use a queue to compare mirror pairs level by level. Enqueue pairs (left.left, right.right) and (left.right, right.left) together and verify each pair matches.

**Algorithm:**
1. Initialize a queue with `(root.left, root.right)`.
2. While the queue is not empty, dequeue a pair.
3. If both are None, continue. If one is None or values differ, return false.
4. Enqueue `(left.left, right.right)` and `(left.right, right.left)`.
5. If the loop completes, return true.

**Code:**
```python
from collections import deque

def isSymmetric(self, root):
    queue = deque([(root.left, root.right)])
    while queue:
        left, right = queue.popleft()
        if not left and not right:
            continue
        if not left or not right or left.val != right.val:
            return False
        queue.append((left.left, right.right))
        queue.append((left.right, right.left))
    return True
```

**Complexity:**
- Time: O(n) — visits each node once.
- Space: O(n) — queue can hold up to n/2 pairs at the widest level.

**When to use this approach:**
- Best when: You want to avoid recursion or the tree may be very deep.
- Avoid when: The tree is balanced and recursion is simpler to write.

## Approach Comparison Table

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Recursive | O(n) | O(h) | Clean code, balanced trees |
| Iterative BFS | O(n) | O(n) | Deep trees, avoiding stack overflow |

## Key Takeaway

Symmetry checking is fundamentally about comparing two subtrees in a mirrored fashion. The pattern of "compare left-left with right-right and left-right with right-left" is unique to mirror problems and distinct from standard equality checks (like Same Tree, which compares left-left with right-left).

## Related Problems
- [Same Tree](../same-tree/) — #100
- [Invert Binary Tree](../invert-binary-tree/) — #226
- [Maximum Depth of Binary Tree](../maximum-depth-of-binary-tree/) — #104
- [Balanced Binary Tree](../balanced-binary-tree/) — #110
