# Diameter of Binary Tree - LeetCode #543

> Original baseline solution credit: Gregory Hogg (@gahogg) https://github.com/gahogg/Leetcode-Solutions

## Problem Statement

Given the root of a binary tree, return the length of the **diameter** of the tree. The diameter is defined as the longest path between any two nodes in the tree. The path length is measured by the number of **edges** between the nodes (not the number of nodes).

The longest path may or may not pass through the root.

### Constraints

- The number of nodes in the tree is in the range `[1, 10^4]`.
- `-100 <= Node.val <= 100`

## Examples

### Example 1

```
Input: root = [1, 2, 3, 4, 5]

        1
       / \
      2   3
     / \
    4   5

Output: 3
Explanation: The longest path is [4, 2, 1, 3] or [5, 2, 1, 3], both of length 3 edges.
```

### Example 2

```
Input: root = [1, 2]

    1
   /
  2

Output: 1
Explanation: The only path is [2, 1], which has length 1 edge.
```

### Example 3

```
Input: root = [1, 2, 3, 4, 5, null, null, null, null, 6, 7]

            1
           / \
          2   3
         / \
        4   5
           / \
          6   7

Output: 4
Explanation: The longest path is [4, 2, 5, 6] or [4, 2, 5, 7], with length 4 edges.
Note that this path does NOT pass through the root.
```

## Solutions

### Solution 1: DFS Tracking Global Maximum (Optimal)

Perform a depth-first traversal computing the height of each subtree. At every node, the diameter passing through that node equals the sum of its left and right subtree heights. Track the maximum diameter seen so far in a variable that persists across recursive calls.

- **Time Complexity:** O(n) -- each node is visited exactly once.
- **Space Complexity:** O(h) -- recursion stack depth equals the tree height (O(log n) balanced, O(n) skewed).

### Solution 2: BFS Level-by-Level Height Calculation

Use an iterative BFS (level-order traversal) combined with a separate height-computation helper. For each node visited during BFS, compute the heights of its left and right subtrees. The diameter candidate at that node is the sum of those two heights. Track the global maximum across all nodes.

- **Time Complexity:** O(n^2) -- BFS visits n nodes, and computing height for each is O(n) in the worst case.
- **Space Complexity:** O(n) -- the queue can hold up to n/2 nodes at the widest level.

## Comparison Table

| Aspect               | DFS Global Max (Solution 1) | BFS + Height Helper (Solution 2) |
|----------------------|-----------------------------|----------------------------------|
| Time Complexity      | O(n)                        | O(n^2)                           |
| Space Complexity     | O(h)                        | O(n)                             |
| Approach             | Bottom-up recursion         | Level-order + repeated height    |
| Implementation       | Concise, elegant            | More verbose, two-pass per node  |
| Best For             | Production / interviews     | Understanding the problem        |

## Key Takeaway

Many tree problems require **tracking global state during a DFS traversal**. Since recursive DFS naturally returns a value up the call stack (here, height), you can "piggyback" a side computation (here, diameter = left_height + right_height) at each node. Use a mutable container (list, class attribute, or nonlocal variable) to carry the global maximum across recursive frames. This pattern recurs in problems like Maximum Path Sum (#124), Longest Univalue Path (#687), and Binary Tree Cameras (#968).

## Related Problems

- [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) -- same global-tracking-during-DFS pattern
- [110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) -- height computation with early termination
- [687. Longest Univalue Path](https://leetcode.com/problems/longest-univalue-path/) -- diameter variant with value constraint
- [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) -- foundational height/depth recursion
