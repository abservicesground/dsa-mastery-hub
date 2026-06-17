# Balanced Binary Tree - LeetCode #110

> Original baseline solution credit: Gregory Hogg (@gahogg) https://github.com/gahogg/Leetcode-Solutions

## Problem Statement

Given the root of a binary tree, determine whether it is **height-balanced**. A binary tree is height-balanced if, for **every** node in the tree, the heights of its left and right subtrees differ by at most 1.

### Constraints

- The number of nodes in the tree is in the range `[0, 5000]`.
- `-10^4 <= Node.val <= 10^4`

## Examples

### Example 1

```
Input: root = [3, 9, 20, null, null, 15, 7]

        3
       / \
      9  20
         / \
        15   7

Output: true
Explanation: Every node's left and right subtree heights differ by at most 1.
```

### Example 2

```
Input: root = [1, 2, 2, 3, 3, null, null, 4, 4]

            1
           / \
          2   2
         / \
        3   3
       / \
      4   4

Output: false
Explanation: Node 1's left subtree has height 3, right subtree has height 1 (difference = 2).
```

### Example 3

```
Input: root = []

Output: true
Explanation: An empty tree is trivially balanced.
```

## Solutions

### Solution 1: Top-Down Recursive (Brute Force)

For every node, compute the height of its left and right subtrees using a helper function, then check whether they differ by more than 1. Recurse into both children. This recalculates heights repeatedly for lower nodes, making it less efficient.

- **Time Complexity:** O(n^2) -- height is computed at each of the n nodes, and each height call is O(n) worst case.
- **Space Complexity:** O(n) -- recursion stack in a skewed tree.

### Solution 2: Bottom-Up Recursive (Optimal)

Compute heights bottom-up with a single DFS pass. If any subtree is found to be unbalanced, immediately return a sentinel value (-1) instead of the real height. This short-circuits further computation and propagates the "unbalanced" signal upward.

- **Time Complexity:** O(n) -- each node is visited exactly once.
- **Space Complexity:** O(h) -- recursion stack depth equals the tree height.

## Comparison Table

| Aspect               | Top-Down (Solution 1) | Bottom-Up (Solution 2)       |
|----------------------|-----------------------|------------------------------|
| Time Complexity      | O(n^2)                | O(n)                         |
| Space Complexity     | O(n)                  | O(h)                         |
| Approach             | Check + recurse down  | Single post-order DFS        |
| Early Termination    | No                    | Yes (returns -1 immediately) |
| Implementation       | Straightforward       | Slightly more subtle         |
| Best For             | Learning the problem  | Interviews / production      |

## Key Takeaway

The bottom-up approach demonstrates a powerful DFS pattern: **overload the return value with a sentinel to signal failure**. Instead of returning just a height, the function returns -1 to mean "this subtree is unbalanced," eliminating the need for a separate boolean flag or repeated work. This single-pass sentinel pattern applies broadly -- for example, returning -1 to indicate an invalid subtree in BST validation or using `float('inf')` as a failure signal in minimum-path problems. Whenever you find yourself making a top-down check that redundantly recomputes information, consider whether a bottom-up pass with a sentinel can collapse the work into O(n).

## Related Problems

- [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) -- height computation with global state tracking
- [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) -- foundational height recursion
- [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) -- bottom-up validation with sentinel
- [333. Largest BST Subtree](https://leetcode.com/problems/largest-bst-subtree/) -- bottom-up DFS returning multiple signals
