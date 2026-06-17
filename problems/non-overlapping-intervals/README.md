# Non-overlapping Intervals (LeetCode #435)

## Problem Statement

Given an array of intervals where `intervals[i] = [start_i, end_i]`, return the minimum number of intervals you need to remove to make the rest of the intervals non-overlapping.

Intervals that only touch at a point (e.g., [1,2] and [2,3]) are considered non-overlapping.

**Constraints:**
- 1 ≤ intervals.length ≤ 10⁵
- intervals[i].length == 2
- -5 × 10⁴ ≤ start_i < end_i ≤ 5 × 10⁴

## Examples

**Example 1:**
```
Input: intervals = [[1,2],[2,3],[3,4],[1,3]]
Output: 1

Remove [1,3] → remaining [1,2],[2,3],[3,4] are non-overlapping.
```

**Example 2:**
```
Input: intervals = [[1,2],[1,2],[1,2]]
Output: 2

Keep one [1,2], remove two.
```

**Example 3:**
```
Input: intervals = [[1,2],[2,3]]
Output: 0

Already non-overlapping (touching endpoints don't count as overlap).
```

## Solutions

### Approach 1 — Greedy by End Time

**Intuition**
This is the classic interval scheduling problem. Sort by end time, then greedily keep each interval that doesn't overlap with the last kept interval. The number of removals = total intervals − maximum non-overlapping set.

Sorting by end time is optimal because keeping intervals that end earliest leaves the most room for future intervals.

**Algorithm**
1. Sort intervals by end time.
2. Track the end of the last kept interval.
3. For each interval: if it starts ≥ prev_end, keep it (update prev_end); otherwise count a removal.
4. Return removal count.

**Code**
```python
def eraseOverlapIntervals(self, intervals):
    intervals.sort(key=lambda x: x[1])
    removals = 0
    prev_end = float('-inf')
    for start, end in intervals:
        if start >= prev_end:
            prev_end = end
        else:
            removals += 1
    return removals
```

**Complexity**
- Time: O(n log n) — dominated by sorting.
- Space: O(1) — in-place sort, two variables.

**When to use this approach**
- Best when: you want the textbook solution to interval scheduling. Sorting by end time directly gives the maximum non-overlapping set.
- Avoid when: you prefer reasoning about start times (Approach 2).

---

### Approach 2 — Greedy by Start Time

**Intuition**
Sort by start time instead. When two intervals overlap, remove the one with the later end (it blocks more future intervals). This is equivalent to the end-time approach but reasons differently about the greedy choice.

**Algorithm**
1. Sort intervals by start time.
2. Track the end of the last kept interval.
3. For each interval: if no overlap, keep it; if overlap, increment removals and keep the interval with the earlier end.
4. Return removal count.

**Code**
```python
def eraseOverlapIntervals(self, intervals):
    intervals.sort()
    removals = 0
    prev_end = float('-inf')
    for start, end in intervals:
        if start >= prev_end:
            prev_end = end
        else:
            removals += 1
            prev_end = min(prev_end, end)
    return removals
```

**Complexity**
- Time: O(n log n) — dominated by sorting.
- Space: O(1).

**When to use this approach**
- Best when: sorting by start feels more natural; the "keep the one ending earlier" logic is intuitive.
- Avoid when: sorting by end (Approach 1) is simpler since you never need the min() logic.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Greedy by End | O(n log n) | O(1) | Textbook interval scheduling |
| Greedy by Start | O(n log n) | O(1) | Intuitive removal reasoning |

## Key Takeaway

"Minimum intervals to remove" is the dual of "maximum non-overlapping intervals" (classic interval scheduling). The answer is always `n - max_non_overlapping`. Sort by end time + greedy selection is the canonical O(n log n) solution. This pattern appears in any problem where you want to maximize the number of compatible activities.

## Related Problems

- [Merge Intervals](../merge-intervals/) — #56 — Merge overlapping intervals
- [Insert Interval](../insert-interval/) — #57 — Insert and merge
- [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) — #252 — Check if any overlap
- [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) — #253 — Minimum rooms needed
- [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) — #452
