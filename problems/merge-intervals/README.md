# 56. Merge Intervals

## Problem Statement

Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge all overlapping intervals and return an array of the non-overlapping intervals that cover all the intervals in the input.

Two intervals overlap if one starts before or when the other ends -- that is, `[a, b]` and `[c, d]` overlap when `a <= d` and `c <= b`. After merging, no two intervals in the result should overlap, and the result should be sorted by start value.

**Constraints:**
- `1 <= intervals.length <= 10^4`
- `intervals[i].length == 2`
- `0 <= start_i <= end_i <= 10^4`

---

## Examples

### Example 1

```
Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
```

**Trace (Sort and Merge):**

```
After sorting by start: [[1,3],[2,6],[8,10],[15,18]]

Step  current    merged (so far)                 action
 1    [1,3]      [[1,3]]                         first interval → add directly
 2    [2,6]      [[1,6]]                         2 <= 3 (overlap) → extend end to max(3,6)=6
 3    [8,10]     [[1,6],[8,10]]                  8 > 6 (no overlap) → append new interval
 4    [15,18]    [[1,6],[8,10],[15,18]]           15 > 10 (no overlap) → append new interval
```

Result: **[[1,6],[8,10],[15,18]]**.

### Example 2

```
Input: intervals = [[1,4],[4,5]]
Output: [[1,5]]
```

**Trace (Sort and Merge):**

```
After sorting by start: [[1,4],[4,5]]

Step  current    merged (so far)    action
 1    [1,4]      [[1,4]]            first interval → add directly
 2    [4,5]      [[1,5]]            4 <= 4 (overlap) → extend end to max(4,5)=5
```

Result: **[[1,5]]** (touching endpoints count as overlapping).

### Example 3

```
Input: intervals = [[1,4],[2,3]]
Output: [[1,4]]
```

**Trace (Sort and Merge):**

```
After sorting by start: [[1,4],[2,3]]

Step  current    merged (so far)    action
 1    [1,4]      [[1,4]]            first interval → add directly
 2    [2,3]      [[1,4]]            2 <= 4 (overlap) → extend end to max(4,3)=4 (unchanged)
```

Result: **[[1,4]]** (the second interval is fully contained within the first).

---

## Solutions

### Approach 1 -- Sort and Merge (New List)

**Intuition**

If we sort the intervals by their start values, then overlapping intervals must be adjacent in the sorted order. We can sweep left to right, maintaining a result list: either extend the last merged interval or start a new one.

The key observation is that after sorting, if `current.start <= merged[-1].end`, the two intervals overlap and we merge by extending the end to `max(merged[-1].end, current.end)`. Otherwise, there is a gap, and the current interval starts a new group.

**Algorithm**

1. Sort `intervals` by start value.
2. Initialize `merged = [intervals[0]]`.
3. For each interval `[start, end]` from index 1 onward:
   - If `start <= merged[-1][1]` (overlap), set `merged[-1][1] = max(merged[-1][1], end)`.
   - Otherwise, append `[start, end]` to `merged`.
4. Return `merged`.

**Code** -- see `solutions.py`, class `SortAndMerge`.

**Complexity**

| | Value | Justification |
|---|---|---|
| Time | O(n log n) | Sorting dominates; the merge sweep is O(n). |
| Space | O(n) | The result list can hold up to n intervals (when none overlap). |

**When to use this approach**

- The standard interview solution -- clean, easy to explain, and handles all edge cases.
- When you need the merged result as a new list and the original input should remain unchanged.

---

### Approach 2 -- Sort and Merge In-Place

**Intuition**

Instead of building a separate result list, we reuse the input array itself. We maintain a write pointer `write` that tracks where the next merged interval should be placed. Every merged interval is written back into the original array, and at the end we truncate to keep only the first `write + 1` entries.

This trades a small amount of clarity for O(1) auxiliary space (the sort is in-place, and no extra list is created).

**Algorithm**

1. Sort `intervals` in-place by start value.
2. Set `write = 0` (the first interval is already in position).
3. For each interval from index 1 to `n - 1`:
   - If `intervals[i][0] <= intervals[write][1]` (overlap), extend: `intervals[write][1] = max(intervals[write][1], intervals[i][1])`.
   - Otherwise, increment `write` and copy: `intervals[write] = intervals[i]`.
4. Return `intervals[:write + 1]`.

**Code** -- see `solutions.py`, class `SortAndMergeInPlace`.

**Complexity**

| | Value | Justification |
|---|---|---|
| Time | O(n log n) | Sorting dominates; the merge sweep is O(n). |
| Space | O(1) | No auxiliary data structure beyond a few variables (sort is in-place in Python with Timsort's O(n) buffer, but no extra list is allocated by us). |

**When to use this approach**

- When memory is constrained and you want to avoid allocating a separate result list.
- When you are allowed to mutate the input array.
- Good follow-up to Approach 1 in interviews to demonstrate space optimization awareness.

---

## Approach Comparison

| Approach | Time | Space | Strengths | Weaknesses |
|---|---|---|---|---|
| Sort and Merge (New List) | O(n log n) | O(n) | Clean, preserves original input | Extra space for result list |
| Sort and Merge In-Place | O(n log n) | O(1) | Minimal extra memory | Mutates input; slightly less readable |

---

## Key Takeaway

Merge Intervals is the prototype for the **sort-then-sweep** interval pattern: sort intervals by one endpoint, then make a single left-to-right pass to combine, count, or query them. This same pattern recurs across dozens of interval problems -- insert intervals, find gaps, count overlaps, schedule meetings. Whenever a problem hands you a list of intervals, sorting first almost always unlocks a clean O(n log n) solution.

---

## Related Problems

- **57. Insert Interval** -- insert a new interval into a sorted, non-overlapping list and merge as needed.
- **252. Meeting Rooms** -- check if any intervals overlap (sort + single-pass check).
- **253. Meeting Rooms II** -- count the maximum number of overlapping intervals (sort + min-heap or sweep line).
- **435. Non-overlapping Intervals** -- find the minimum number of intervals to remove to eliminate all overlaps.
- **986. Interval List Intersections** -- two-pointer merge of two sorted interval lists.
