# Meeting Rooms (LeetCode #252)

## Problem Statement

Given an array of meeting time intervals [[start, end], ...], determine if a person could attend all meetings (no overlaps).

**Constraints:**
- 0 ≤ intervals.length ≤ 10⁴

## Examples

**Example 1:**
```
Input: intervals = [[0,30],[5,10],[15,20]]
Output: false (overlap: [0,30] and [5,10])
```

**Example 2:**
```
Input: intervals = [[7,10],[2,4]]
Output: true
```

## Solutions

### Approach 1 — Sort and Check

**Intuition**
Sort by start time. If any meeting starts before the previous one ends, there's an overlap.

**Code**
```python
def canAttendMeetings(self, intervals):
    intervals.sort()
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i-1][1]:
            return False
    return True
```

**Complexity**
- Time: O(n log n). Space: O(1).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Sort + Check | O(n log n) | O(1) | Only approach needed |

## Key Takeaway

Sorting intervals by start time makes overlap detection a single linear scan. This is the foundation for all interval problems.

## Related Problems

- [Merge Intervals](../merge-intervals/) — #56
- [Non-overlapping Intervals](../non-overlapping-intervals/) — #435
- [Insert Interval](../insert-interval/) — #57
