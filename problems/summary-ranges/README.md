# Summary Ranges (LeetCode #228)

## Problem Statement

Given a sorted unique integer array `nums`, return the smallest sorted list of ranges that cover all numbers in the array exactly. Each range `[a, b]` is represented as `"a->b"` if `a != b`, or `"a"` if `a == b`.

**Constraints:** 0 ≤ nums.length ≤ 20, -2³¹ ≤ nums[i] ≤ 2³¹ - 1, all values are unique, nums is sorted in ascending order.

## Examples

**Example 1:** `nums = [0,1,2,4,5,7]` → `["0->2","4->5","7"]`
Ranges: 0-1-2 are consecutive, 4-5 are consecutive, 7 is alone.

**Example 2:** `nums = [0,2,3,4,8,9]` → `["0","2->4","8->9"]`

## Solutions

### Approach 1 — Two Pointers

**Intuition:** Walk through the array tracking the start of each consecutive run. When a gap is found (nums[i] - nums[i-1] > 1) or we reach the end, emit the range from start to the current element.

**Algorithm:**
1. Initialize `i = 0`.
2. While `i < n`, record `start = nums[i]`.
3. Advance `i` while the next element is consecutive (`nums[i+1] == nums[i] + 1`).
4. If `start == nums[i]`, append `"start"`. Otherwise append `"start->nums[i]"`.
5. Move `i` forward to the next unprocessed element.

**Code:**
```python
def summaryRanges(self, nums):
    ranges = []
    i = 0
    while i < len(nums):
        start = nums[i]
        while i + 1 < len(nums) and nums[i + 1] == nums[i] + 1:
            i += 1
        if start == nums[i]:
            ranges.append(str(start))
        else:
            ranges.append(f"{start}->{nums[i]}")
        i += 1
    return ranges
```

**Complexity:**
- Time: O(n) — each element visited exactly once.
- Space: O(1) — excluding the output list.

**When to use this approach:**
- Best when: You want a clean, single-pass solution.
- Avoid when: Never — this is optimal.

### Approach 2 — Groupby with Enumerate Trick

**Intuition:** For consecutive numbers, the difference `nums[i] - i` is constant. Group by this difference and each group forms a range.

**Algorithm:**
1. Compute `nums[i] - i` for each element.
2. Group consecutive elements with the same `nums[i] - i`.
3. For each group, the range is from the first to the last element.

**Code:**
```python
from itertools import groupby

def summaryRanges(self, nums):
    ranges = []
    for _, group in groupby(enumerate(nums), lambda p: p[1] - p[0]):
        elems = [val for _, val in group]
        if elems[0] == elems[-1]:
            ranges.append(str(elems[0]))
        else:
            ranges.append(f"{elems[0]}->{elems[-1]}")
    return ranges
```

**Complexity:**
- Time: O(n) — single pass through the array.
- Space: O(n) — materializes each group.

**When to use this approach:**
- Best when: You want a Pythonic, functional-style solution.
- Avoid when: Space efficiency matters or in interview settings where clarity of logic is preferred.

## Approach Comparison Table

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Two Pointers | O(n) | O(1) | Interviews, minimal space |
| Groupby | O(n) | O(n) | Pythonic conciseness |

## Key Takeaway

The `value - index` trick for identifying consecutive runs is a powerful pattern. It transforms "find consecutive sequences" into "find groups with equal keys," which appears in problems involving merging intervals, consecutive number grouping, and streak detection.

## Related Problems
- [Merge Intervals](../merge-intervals/) — #56
- [Missing Number](../missing-number/) — #268
- [Longest Consecutive Sequence](../longest-consecutive-sequence/) — #128
