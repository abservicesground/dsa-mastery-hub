# Subsets II (LeetCode #90)

## Problem Statement

Given an integer array `nums` that may contain duplicates, return all possible subsets. The solution must not contain duplicate subsets.

**Constraints:**
- 1 ≤ nums.length ≤ 10
- -10 ≤ nums[i] ≤ 10

## Examples

**Example 1:**
```
Input: nums = [1,2,2]
Output: [[],[1],[1,2],[1,2,2],[2],[2,2]]
```

## Solutions

### Approach 1 — Backtracking with Skip

**Intuition**
Sort the array so duplicates are adjacent. During backtracking, skip duplicate elements at the same recursion level to avoid generating duplicate subsets.

**Code**
```python
def subsetsWithDup(self, nums):
    nums.sort()
    result = []
    def backtrack(start, current):
        result.append(current[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue  # Skip duplicates at same level
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()
    backtrack(0, [])
    return result
```

**Complexity**
- Time: O(n × 2ⁿ). Space: O(n) recursion depth.

**When to use this approach**
- Best when: always — clean extension of Subsets I.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Backtracking + Skip | O(n·2ⁿ) | O(n) | Standard approach |

## Key Takeaway

The "sort + skip duplicates at the same recursion level" pattern is reusable across many combinatorial problems: Combination Sum II, Permutations II, etc. The condition `i > start and nums[i] == nums[i-1]` ensures we only use a duplicate value once per branching point.

## Related Problems

- [Subsets](../subsets/) — #78 — Without duplicates
- [Combinations](../combinations/) — #77
- [Combination Sum](../combination-sum/) — #39
- [Permutations](../permutations/) — #46
