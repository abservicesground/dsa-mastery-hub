# 128. Longest Consecutive Sequence

## Problem Statement

Given an unsorted array of integers `nums`, find the length of the longest sequence of consecutive integers (e.g., `1, 2, 3, 4`). The elements do not need to be adjacent in the array — only their values matter.

You must write an algorithm that runs in **O(n)** time.

**Constraints:**
- `0 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## Examples

### Example 1

**Input:** `nums = [100, 4, 200, 1, 3, 2]`
**Output:** `4`

**Trace:** The consecutive sequence is `1, 2, 3, 4`. Using the hash set approach, we insert all values into a set: `{100, 4, 200, 1, 3, 2}`. We scan each element and check if it is the *start* of a sequence (i.e., `num - 1` is not in the set). For `1`, since `0` is not in the set, it starts a sequence — we count forward: `1 -> 2 -> 3 -> 4`, length 4. For `100`, `99` is absent, so it starts a sequence of length 1. Same for `200`. Elements `2`, `3`, `4` are skipped because their predecessors exist. The longest is 4.

### Example 2

**Input:** `nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]`
**Output:** `9`

**Trace:** After deduplication the set is `{0, 1, 2, 3, 4, 5, 6, 7, 8}`. Only `0` qualifies as a sequence start (`-1` is absent). Counting forward from `0`: `0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8`, length 9. Every other element has a predecessor in the set and is skipped. The answer is 9.

### Example 3

**Input:** `nums = []`
**Output:** `0`

**Trace:** The array is empty, so there are no elements and no sequences. Return 0.

## Solutions

### Approach 1 — Brute Force (Sort-Based)

**Intuition:** If the array is sorted, consecutive sequences become adjacent runs. We sort first and then walk through the array, extending the current run when the next value is exactly one more than the previous, resetting when it is not.

**Algorithm:**
1. Handle the edge case: if `nums` is empty, return `0`.
2. Sort the array.
3. Initialize `longest = 1` and `current_length = 1`.
4. Iterate from index `1` to `n - 1`:
   - If `nums[i] == nums[i - 1]`, skip (duplicate — does not break or extend the run).
   - If `nums[i] == nums[i - 1] + 1`, extend the current run: `current_length += 1`.
   - Otherwise, reset: `current_length = 1`.
   - Update `longest = max(longest, current_length)` after each step.
5. Return `longest`.

**Code:**
```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        nums.sort()
        longest = 1
        current_length = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                continue
            elif nums[i] == nums[i - 1] + 1:
                current_length += 1
            else:
                current_length = 1
            longest = max(longest, current_length)
        return longest
```

**Complexity:**
- **Time: O(n log n)** — Dominated by the sort. The subsequent linear scan is O(n), absorbed by the sort cost.
- **Space: O(1) auxiliary** — In-place sort. Python's Timsort uses O(n) internally for merges, but no additional data structures are allocated by our code.

**When to use this approach:** When O(n log n) is acceptable and you want a simple, easy-to-verify solution. Also useful when the input is already nearly sorted (Timsort runs in O(n) on nearly sorted data). Does not satisfy the problem's O(n) requirement, but is a solid starting point in an interview before optimizing.

---

### Approach 2 — Hash Set with Sequence Start Detection

**Intuition:** Put every number into a hash set for O(1) lookups. A number is the *start* of a consecutive sequence if and only if `num - 1` is not in the set. For each start, count forward (`num + 1`, `num + 2`, ...) until the chain breaks. Every element is visited at most twice — once in the outer loop and at most once as part of a forward chain — giving O(n) total work.

**Algorithm:**
1. Insert all elements into a set (automatically removes duplicates).
2. Initialize `longest = 0`.
3. For each `num` in the set:
   - If `num - 1` is in the set, skip — this element is part of a chain started by a smaller value.
   - Otherwise, count forward: `length = 1`, `next_num = num + 1`. While `next_num` is in the set, increment `length` and `next_num`.
   - Update `longest = max(longest, length)`.
4. Return `longest`.

**Code:**
```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        longest = 0
        for num in s:
            if num - 1 not in s:
                next_num = num + 1
                length = 1
                while next_num in s:
                    length += 1
                    next_num += 1
                longest = max(longest, length)
        return longest
```

**Complexity:**
- **Time: O(n)** — Building the set is O(n). In the main loop, the `if num - 1 not in s` check ensures that the inner `while` loop only runs for sequence starts. Each element is extended through at most once across all iterations of the outer loop. Total work across all inner iterations is at most n, so the overall time is O(n).
- **Space: O(n)** — The set stores up to n distinct elements.

**When to use this approach:** This is the standard optimal solution for this problem. It satisfies the O(n) time requirement, is easy to understand, and is the approach most interviewers expect. Prefer this unless you have a specific reason to use Union-Find (e.g., the problem is framed as a connectivity/grouping problem).

---

### Approach 3 — Union-Find (Disjoint Set Union)

**Intuition:** Think of each number as a node. Two numbers that differ by 1 belong to the same "component." We use a Union-Find structure to merge neighboring values. After all unions, the size of the largest component is the answer.

**Algorithm:**
1. Map each unique number to an index. Initialize a Union-Find with `parent` and `size` arrays.
2. For each number `num` in the set, if `num + 1` also exists, union `num` and `num + 1`.
3. After all unions, return the maximum component size.

**Code:**
```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0

        num_set = set(nums)
        num_to_index = {num: i for i, num in enumerate(num_set)}
        n = len(num_to_index)
        parent = list(range(n))
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path compression (halving)
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if size[ra] < size[rb]:  # union by size — attach smaller tree to larger
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

        for num in num_set:
            if num + 1 in num_to_index:
                union(num_to_index[num], num_to_index[num + 1])

        return max(size)
```

**Complexity:**
- **Time: O(n * alpha(n)) which is effectively O(n)** — Each `find` and `union` operation runs in O(alpha(n)) amortized time, where alpha is the inverse Ackermann function (<=4 for any practical input size). We perform at most n union operations, so total time is O(n * alpha(n)), which is O(n) for all practical purposes.
- **Space: O(n)** — The `parent`, `size`, and `num_to_index` structures each store up to n elements.

**When to use this approach:** When the problem is naturally framed as a connectivity or grouping problem (e.g., merging intervals, connected components in a graph). Union-Find generalizes better than the hash set approach to dynamic settings where elements arrive one at a time and you need to maintain component sizes online. For this specific problem it is more complex than needed, but demonstrates an important technique.

## Approach Comparison

| Approach | Time | Space | Modifies Input | Key Technique |
|---|---|---|---|---|
| Sort-Based | O(n log n) | O(1)* | Yes | Adjacent-element comparison |
| Hash Set + Start Detection | O(n) | O(n) | No | Skip non-starts via `num - 1` check |
| Union-Find | O(n) amortized | O(n) | No | Merge consecutive neighbors into components |

\* O(1) auxiliary with in-place sort; O(n) if using `sorted()` to preserve the original array.

## Key Takeaway

The core insight is the **sequence start detection** trick: by checking `num - 1 not in set`, you guarantee each consecutive chain is traversed exactly once from its smallest element. This converts a potentially quadratic scan into a clean O(n) pass. The same "only start processing from a boundary" technique appears in many problems — whenever you need to find runs, streaks, or chains in unordered data, ask: "Can I identify the start of each group in O(1) and skip non-starts?"

## Related Problems

- **217. Contains Duplicate** — Simpler hash set problem; checks for any repeated value.
- **298. Binary Tree Longest Consecutive Sequence** — Consecutive sequences in a tree structure (DFS).
- **549. Binary Tree Longest Consecutive Sequence II** — Extends 298 to allow both increasing and decreasing paths.
- **1. Two Sum** — Another hash-based O(n) solution that avoids brute-force pairing.
- **56. Merge Intervals** — Sort-based approach to grouping overlapping ranges (related grouping pattern).
- **721. Accounts Merge** — Union-Find applied to group connected components.
