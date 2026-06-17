# Insert Interval (LeetCode #57)

## Problem Statement

You are given an array of non-overlapping intervals `intervals` where `intervals[i] = [start_i, end_i]`, sorted in ascending order by start. You are also given an interval `newInterval = [start, end]`. Insert `newInterval` into `intervals` such that the result is still sorted and non-overlapping, merging overlapping intervals as needed.

**Constraints:**
- 0 ≤ intervals.length ≤ 10⁴
- intervals[i].length == 2
- 0 ≤ start_i ≤ end_i ≤ 10⁵
- intervals is sorted by start_i in ascending order
- newInterval.length == 2
- 0 ≤ start ≤ end ≤ 10⁵

## Examples

**Example 1:**
```
Input: intervals = [[1,3],[6,9]], newInterval = [2,5]
Output: [[1,5],[6,9]]

[1,3] overlaps with [2,5] → merge to [1,5].
[6,9] starts after 5 → keep as is.
```

**Example 2:**
```
Input: intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
Output: [[1,2],[3,10],[12,16]]

[1,2] ends before 4 → keep.
[3,5] overlaps [4,8] → merge start.
[6,7] overlaps [4,8] → absorbed.
[8,10] overlaps [4,8] → merge end → [3,10].
[12,16] starts after 10 → keep.
```

## Solutions

### Approach 1 — Linear Scan (Three Phases)

**Intuition**
Since intervals are sorted and non-overlapping, we can split the work into three clean phases: (1) intervals entirely before the new one, (2) intervals that overlap and need merging, (3) intervals entirely after.

**Algorithm**
1. Add all intervals whose end < newInterval's start (no overlap).
2. Merge all intervals whose start ≤ newInterval's end by expanding newInterval's boundaries.
3. Add newInterval (now merged) and all remaining intervals.

**Code**
```python
def insert(self, intervals, newInterval):
    result = []
    i = 0
    n = len(intervals)
    # Phase 1: before
    while i < n and intervals[i][1] < newInterval[0]:
        result.append(intervals[i])
        i += 1
    # Phase 2: merge overlapping
    while i < n and intervals[i][0] <= newInterval[1]:
        newInterval[0] = min(newInterval[0], intervals[i][0])
        newInterval[1] = max(newInterval[1], intervals[i][1])
        i += 1
    result.append(newInterval)
    # Phase 3: after
    while i < n:
        result.append(intervals[i])
        i += 1
    return result
```

**Complexity**
- Time: O(n) — single pass through all intervals.
- Space: O(n) — output array.

**When to use this approach**
- Best when: you want a clean, interview-ready solution. The three-phase structure eliminates edge-case confusion.
- Avoid when: you need to find the insertion point faster than O(n) for a different overall algorithm (rare).

---

### Approach 2 — Binary Search + Merge

**Intuition**
Use binary search to find the range of overlapping intervals in O(log n), then merge. The overall time is still O(n) due to array construction, but the constant factor is better when few intervals overlap.

**Algorithm**
1. Binary search for the leftmost interval that could overlap (start ≤ newInterval's end).
2. Binary search for the rightmost interval that could overlap (end ≥ newInterval's start).
3. Merge the overlapping range into one interval.
4. Concatenate: before + merged + after.

**Code**
```python
def insert(self, intervals, newInterval):
    if not intervals:
        return [newInterval]
    result = []
    i, n = 0, len(intervals)
    # Find first overlapping interval
    left = 0
    while left < n and intervals[left][1] < newInterval[0]:
        left += 1
    # Find last overlapping interval
    right = left
    while right < n and intervals[right][0] <= newInterval[1]:
        right += 1
    # Merge boundaries
    if left < right:
        newInterval[0] = min(newInterval[0], intervals[left][0])
        newInterval[1] = max(newInterval[1], intervals[right - 1][1])
    return intervals[:left] + [newInterval] + intervals[right:]
```

**Complexity**
- Time: O(n) — array concatenation is O(n) regardless.
- Space: O(n) — new output array.

**When to use this approach**
- Best when: few intervals overlap and you want to minimize comparisons.
- Avoid when: the linear scan is simpler and equally fast for most inputs.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Linear Scan | O(n) | O(n) | Cleanest code, fewest edge cases |
| Binary Search | O(n) | O(n) | Fewer comparisons when overlap is small |

## Key Takeaway

The three-phase pattern — before, overlapping, after — is the canonical way to handle interval insertion and merging. It eliminates most edge cases by letting each phase handle exactly one concern. This same decomposition applies to any problem where you insert into a sorted, non-overlapping sequence.

## Related Problems

- [Merge Intervals](../merge-intervals/) — #56 — Merge all overlapping intervals
- [Non-overlapping Intervals](../non-overlapping-intervals/) — #435 — Minimum removals
- [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) — #253
- [Range Module](https://leetcode.com/problems/range-module/) — #715
- [Data Stream as Disjoint Intervals](https://leetcode.com/problems/data-stream-as-disjoint-intervals/) — #352
