# Subsets (LeetCode #78)

## Problem Statement

Given an integer array `nums` of unique elements, return all possible subsets (the power set). The solution set must not contain duplicate subsets.

**Constraints:**
- 1 ≤ nums.length ≤ 10
- -10 ≤ nums[i] ≤ 10
- All elements are unique

## Examples

**Example 1:**
```
Input: nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
```

## Solutions

### Approach 1 — Backtracking

**Intuition**
At each index, choose to include or exclude the element. Recurse on the remaining elements. Every path through the decision tree yields a unique subset.

**Algorithm**
1. Start with empty subset and index 0.
2. Add current subset to result.
3. For each element from index to end: add it, recurse from index+1, remove it.

**Code**
```python
def subsets(self, nums):
    result = []
    def backtrack(start, current):
        result.append(current[:])
        for i in range(start, len(nums)):
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()
    backtrack(0, [])
    return result
```

**Complexity**
- Time: O(n × 2ⁿ) — 2ⁿ subsets, each takes O(n) to copy.
- Space: O(n) recursion depth.

**When to use this approach**
- Best when: standard approach for enumeration problems.

---

### Approach 2 — Iterative (Cascading)

**Intuition**
Start with [[]]. For each number, copy all existing subsets and append the number to each copy.

**Code**
```python
def subsets(self, nums):
    result = [[]]
    for num in nums:
        result += [subset + [num] for subset in result]
    return result
```

**Complexity**
- Time: O(n × 2ⁿ). Space: O(n × 2ⁿ).

**When to use this approach**
- Best when: clean iterative solution.

---

### Approach 3 — Bitmask

**Intuition**
Each subset maps to a bitmask of length n. Bit i set means include nums[i]. Enumerate all 2ⁿ masks.

**Code**
```python
def subsets(self, nums):
    n = len(nums)
    return [[nums[j] for j in range(n) if i & (1 << j)] for i in range(1 << n)]
```

**Complexity**
- Time: O(n × 2ⁿ). Space: O(n × 2ⁿ).

**When to use this approach**
- Best when: bit manipulation practice.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Backtracking | O(n·2ⁿ) | O(n) stack | Extensible to Subsets II |
| Cascading | O(n·2ⁿ) | O(n·2ⁿ) | Clean iterative |
| Bitmask | O(n·2ⁿ) | O(n·2ⁿ) | Bit manipulation |

## Key Takeaway

Subset generation is the foundation of combinatorial enumeration. The backtracking approach (include/exclude at each step) is the same framework used for combinations, permutations, and partition problems. The cascading approach shows the inductive structure: subsets(n) = subsets(n-1) + [s + [nums[n]] for s in subsets(n-1)].

## Related Problems

- [Subsets II](https://leetcode.com/problems/subsets-ii/) — #90 — With duplicates
- [Combinations](../combinations/) — #77 — Fixed-size subsets
- [Permutations](../permutations/) — #46 — Order matters
- [Combination Sum](../combination-sum/) — #39
- [Letter Combinations of a Phone Number](../letter-combinations-of-a-phone-number/) — #17
