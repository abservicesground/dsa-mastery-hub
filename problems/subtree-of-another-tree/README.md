# 572. Subtree of Another Tree

**Difficulty:** Easy  
**Topics:** Tree, Depth-First Search, Binary Tree, String Matching  
**Credit:** Solution approach inspired by Gregory Hogg (@gahogg)

---

## Problem Statement

Given the roots of two binary trees `root` and `subRoot`, return `true` if there is a subtree of `root` with the same structure and node values as `subRoot`, or `false` otherwise.

A subtree of a binary tree `tree` is a tree that consists of a node in `tree` and all of that node's descendants. The tree `tree` could also be considered a subtree of itself.

**Constraints:**
- The number of nodes in the `root` tree is in the range `[1, 2000]`.
- The number of nodes in the `subRoot` tree is in the range `[1, 1000]`.
- `-10^4 <= Node.val <= 10^4`

---

## Examples

### Example 1

```
Input:
    root:          subRoot:
        3              4
       / \            / \
      4   5          1   2
     / \
    1   2

Output: true
Explanation: The left subtree rooted at node 4 in root is identical to subRoot.
```

### Example 2

```
Input:
    root:          subRoot:
        3              4
       / \            / \
      4   5          1   2
     / \
    1   2
       /
      0

Output: false
Explanation: Although there is a node with value 4 in root, its subtree has an
extra node (0) that makes it different from subRoot.
```

### Example 3

```
Input:
    root:          subRoot:
        1              1
       /
      1

Output: true
Explanation: subRoot is identical to the root tree itself.
```

---

## Solutions

### Solution 1: Recursive Check at Every Node

**Approach:** For every node in `root`, check whether the subtree rooted at that node is identical to `subRoot`. The identity check (`is_same_tree`) compares structure and values recursively. If any node in `root` produces a match, return `true`.

- **Time Complexity:** O(m * n) where m = nodes in root, n = nodes in subRoot
- **Space Complexity:** O(n) due to recursion depth (worst case for skewed trees)

### Solution 2: String Serialization with Substring Matching

**Approach:** Serialize both trees into strings using preorder traversal with sentinel markers for null nodes. Then check if the serialized `subRoot` string appears as a substring within the serialized `root` string. Sentinel markers prevent false matches from partial node values.

- **Time Complexity:** O(m + n) using efficient substring matching (Python `in` operator)
- **Space Complexity:** O(m + n) for storing the serialized strings

---

## Comparison Table

| Approach                        | Time     | Space    | Pros                              | Cons                                 |
|---------------------------------|----------|----------|-----------------------------------|--------------------------------------|
| Recursive check at every node   | O(m * n) | O(n)     | Intuitive, easy to implement      | Slower for large trees               |
| String serialization + matching | O(m + n) | O(m + n) | Linear time, leverages built-ins  | Extra memory for serialized strings  |

---

## Key Takeaway

The brute-force approach of checking `isSameTree` at every node is the most natural and easiest to reason about. However, by converting the structural comparison into a string matching problem, we can reduce the time complexity from O(m * n) to O(m + n). The critical detail in the serialization approach is using unique delimiters (like `#` for null and `,` between nodes) to avoid false positives where different tree structures produce the same string.

---

## Related Problems

- [100. Same Tree](https://leetcode.com/problems/same-tree/) - Core helper used in Solution 1
- [101. Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) - Similar recursive structure comparison
- [226. Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) - Tree traversal and transformation
- [652. Find Duplicate Subtrees](https://leetcode.com/problems/find-duplicate-subtrees/) - Subtree serialization and comparison
