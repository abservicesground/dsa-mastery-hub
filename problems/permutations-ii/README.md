# Permutations II (LeetCode #47)

## Problem Statement

Given a collection of numbers that might contain duplicates, return all possible unique permutations.

**Constraints:**
- 1 ≤ nums.length ≤ 8
- -10 ≤ nums[i] ≤ 10

## Examples

**Example 1:**
```
Input: nums = [1,1,2]
Output: [[1,1,2],[1,2,1],[2,1,1]]
```

## Solutions

### Approach 1 — Backtracking with Counter

**Intuition**
Use a frequency counter instead of a visited array. At each position, try each unique number with remaining count > 0. This naturally avoids duplicate permutations.

**Code**
```python
def permuteUnique(self, nums):
    from collections import Counter
    result = []
    counter = Counter(nums)
    def backtrack(path):
        if len(path) == len(nums):
            result.append(path[:])
            return
        for num in counter:
            if counter[num] > 0:
                counter[num] -= 1
                path.append(num)
                backtrack(path)
                path.pop()
                counter[num] += 1
    backtrack([])
    return result
```

**Complexity**
- Time: O(n! / (k₁!·k₂!·...)) for unique permutations. Space: O(n).

**When to use this approach**
- Best when: always — Counter approach is cleaner than sort + skip.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Counter Backtrack | O(n!/∏kᵢ!) | O(n) | Clean, no duplicates |

## Key Takeaway

For permutations with duplicates, using a Counter (or frequency map) to drive the backtracking is cleaner than tracking visited indices and skipping. Each recursive call iterates over unique numbers, not positions, which inherently avoids duplicates.

## Related Problems

- [Permutations](../permutations/) — #46 — No duplicates
- [Subsets II](../subsets-ii/) — #90 — Duplicate handling
- [Combination Sum II](../combination-sum-ii/) — #40
