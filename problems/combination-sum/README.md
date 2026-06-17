# 39. Combination Sum

## Problem Statement

Given an array of **distinct** integers `candidates` and a target integer `target`, return all **unique combinations** of `candidates` where the chosen numbers sum to `target`.

The **same** number may be chosen from `candidates` an **unlimited number of times**. Two combinations are unique if the frequency of at least one of the chosen numbers is different.

**Constraints:**
- `1 <= candidates.length <= 30`
- `2 <= candidates[i] <= 40`
- All elements of `candidates` are **distinct**
- `1 <= target <= 40`

## Examples

### Example 1

**Input:** `candidates = [2, 3, 6, 7], target = 7`
**Output:** `[[2, 2, 3], [7]]`

**Trace (Backtracking with index):**
```
backtrack(start=0, current=[], remaining=7)
  pick 2 -> backtrack(start=0, current=[2], remaining=5)
    pick 2 -> backtrack(start=0, current=[2,2], remaining=3)
      pick 2 -> backtrack(start=0, current=[2,2,2], remaining=1)
        pick 2 -> remaining=-1 < 0, return
        pick 3 -> remaining=-2 < 0, return
        ...all too large, return
      pick 3 -> remaining=0 -> FOUND [2,2,3]
      pick 6 -> remaining=-3 < 0, return
      pick 7 -> remaining=-4 < 0, return
    pick 3 -> backtrack(start=1, current=[2,3], remaining=2)
      pick 3 -> remaining=-1 < 0, return
      ...all too large, return
    pick 6 -> remaining=-1 < 0, return
    pick 7 -> remaining=-2 < 0, return
  pick 3 -> backtrack(start=1, current=[3], remaining=4)
    pick 3 -> backtrack(start=1, current=[3,3], remaining=1)
      pick 3 -> remaining=-2 < 0, return
      ...all too large, return
    pick 6 -> remaining=-2 < 0, return
    pick 7 -> remaining=-3 < 0, return
  pick 6 -> backtrack(start=2, current=[6], remaining=1)
    pick 6 -> remaining=-5 < 0, return
    pick 7 -> remaining=-6 < 0, return
  pick 7 -> backtrack(start=3, current=[7], remaining=0) -> FOUND [7]

Result: [[2, 2, 3], [7]]
```

### Example 2

**Input:** `candidates = [2, 3, 5], target = 8`
**Output:** `[[2, 2, 2, 2], [2, 3, 3], [3, 5]]`

**Trace (Backtracking with sorting and pruning):**
```
Sorted candidates: [2, 3, 5]

backtrack(start=0, current=[], remaining=8)
  pick 2 -> backtrack(start=0, current=[2], remaining=6)
    pick 2 -> backtrack(start=0, current=[2,2], remaining=4)
      pick 2 -> backtrack(start=0, current=[2,2,2], remaining=2)
        pick 2 -> remaining=0 -> FOUND [2,2,2,2]
        pick 3 -> remaining=-1 < 0, PRUNE (sorted, all later >= 3)
      pick 3 -> backtrack(start=1, current=[2,2,3], remaining=1)
        pick 3 -> remaining=-2 < 0, PRUNE
      pick 5 -> remaining=-1 < 0, PRUNE
    pick 3 -> backtrack(start=1, current=[2,3], remaining=3)
      pick 3 -> remaining=0 -> FOUND [2,3,3]
      pick 5 -> remaining=-2 < 0, PRUNE
    pick 5 -> backtrack(start=2, current=[2,5], remaining=1)
      pick 5 -> remaining=-4 < 0, PRUNE
  pick 3 -> backtrack(start=1, current=[3], remaining=5)
    pick 3 -> backtrack(start=1, current=[3,3], remaining=2)
      pick 3 -> remaining=-1 < 0, PRUNE
    pick 5 -> remaining=0 -> FOUND [3,5]
  pick 5 -> backtrack(start=2, current=[5], remaining=3)
    pick 5 -> remaining=-2 < 0, PRUNE

Result: [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
```

## Solutions

### Approach 1 -- Backtracking with Index Tracking

**Intuition**

This is a classic backtracking problem. At each step, we decide which candidate to add to our current combination. The key insight for avoiding duplicate combinations is to only consider candidates at index `start` or later. By never going backward in the candidates list, we ensure each unique combination is generated exactly once. Since the same number can be reused, we pass the current index (not `start + 1`) when recursing after picking a candidate.

**Algorithm**

1. Define a recursive function `backtrack(start, current, remaining)`.
2. If `remaining == 0`, a valid combination has been found -- add a copy to the result.
3. If `remaining < 0`, overshoot -- return.
4. For each candidate from index `start` to the end, add it to `current`, recurse with `remaining - candidates[i]`, then remove it (backtrack).

**Code**

```python
class Solution:
    def combinationSum(self, candidates, target):
        result = []

        def backtrack(start, current, remaining):
            if remaining == 0:
                result.append(current[:])
                return
            if remaining < 0:
                return
            for i in range(start, len(candidates)):
                current.append(candidates[i])
                backtrack(i, current, remaining - candidates[i])
                current.pop()

        backtrack(0, [], target)
        return result
```

**Complexity**

- **Time: O(n^(t/m))** -- Where `n` is the number of candidates, `t` is the target value, and `m` is the minimum candidate value. In the worst case, the recursion tree has depth `t/m` with a branching factor of `n`.
- **Space: O(t/m)** -- The recursion stack depth is at most `t/m` (the longest possible combination). The output list is not counted toward auxiliary space.

**When to use this approach**

The most intuitive backtracking approach. Works well when candidates are not sorted and you want clean, easy-to-understand code. This is the standard solution most interviewers expect.

---

### Approach 2 -- Backtracking with Sorting and Pruning

**Intuition**

By sorting the candidates array first, we gain a powerful optimization: once a candidate exceeds the remaining target, all subsequent candidates will also exceed it (since they are larger or equal). This lets us `break` out of the loop early, pruning large subtrees from the recursion and significantly reducing the number of recursive calls.

**Algorithm**

1. Sort `candidates` in ascending order.
2. Define a recursive function `backtrack(start, current, remaining)`.
3. If `remaining == 0`, record the combination.
4. For each candidate from index `start` onward:
   - If `candidates[i] > remaining`, **break** (all remaining candidates are too large).
   - Otherwise, add the candidate, recurse, and backtrack.

**Code**

```python
class Solution:
    def combinationSum(self, candidates, target):
        candidates.sort()
        result = []

        def backtrack(start, current, remaining):
            if remaining == 0:
                result.append(current[:])
                return
            for i in range(start, len(candidates)):
                if candidates[i] > remaining:
                    break
                current.append(candidates[i])
                backtrack(i, current, remaining - candidates[i])
                current.pop()

        backtrack(0, [], target)
        return result
```

**Complexity**

- **Time: O(n^(t/m))** -- Same worst-case as Approach 1, but the sort-based pruning eliminates many branches in practice, making it faster on average.
- **Space: O(t/m)** -- Same recursion depth. Sorting is in-place (O(1) extra beyond the sort itself, or O(n) for Timsort internals).

**When to use this approach**

Preferred when you want to optimize runtime in practice. The early termination via `break` avoids exploring branches that can never lead to valid combinations. Especially effective when candidates contain large values relative to the target.

## Approach Comparison

| Approach | Time | Space | Pruning | Notes |
|---|---|---|---|---|
| Backtracking + Index | O(n^(t/m)) | O(t/m) | None | Clean and simple; standard interview answer |
| Backtracking + Sort & Prune | O(n^(t/m)) | O(t/m) | Early break | Faster in practice; fewer recursive calls |

## Key Takeaway

Combination Sum exemplifies the **backtracking template** for combination problems: (1) choose a candidate, (2) recurse with updated state, (3) un-choose (backtrack). The critical detail is the `start` index parameter -- by only considering candidates at or after the current index, we generate combinations in non-decreasing order and avoid duplicates without needing a set. This same template adapts to Combination Sum II (skip adjacent duplicates), Combination Sum III (fixed count), and Permutations (use a visited array instead of a start index).

## Related Problems

- [40. Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) -- Each number used at most once; skip duplicates in sorted array.
- [216. Combination Sum III](https://leetcode.com/problems/combination-sum-iii/) -- Exactly k numbers from 1-9 that sum to n.
- [377. Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/) -- Count permutations (order matters); solved with DP instead of backtracking.
- [77. Combinations](https://leetcode.com/problems/combinations/) -- Generate all k-element combinations from 1 to n; same backtracking skeleton.
- [46. Permutations](https://leetcode.com/problems/permutations/) -- Order matters; uses visited set instead of start index.
