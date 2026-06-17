# Meeting Rooms II (LeetCode #253)

## Problem Statement

Given an array of meeting intervals, find the minimum number of conference rooms required.

**Constraints:**
- 1 ≤ intervals.length ≤ 10⁴

## Examples

**Example 1:**
```
Input: intervals = [[0,30],[5,10],[15,20]]
Output: 2
[0,30] and [5,10] overlap → need 2 rooms. [15,20] can reuse a room after [5,10] ends.
```

## Solutions

### Approach 1 — Min-Heap

**Intuition**
Sort by start time. Use a min-heap tracking end times of active meetings. For each meeting, if the earliest ending meeting ends before the new one starts, reuse that room (pop from heap). Always push the new meeting's end time.

**Code**
```python
def minMeetingRooms(self, intervals):
    import heapq
    intervals.sort()
    heap = []
    for start, end in intervals:
        if heap and heap[0] <= start:
            heapq.heapreplace(heap, end)
        else:
            heapq.heappush(heap, end)
    return len(heap)
```

**Complexity**
- Time: O(n log n). Space: O(n).

---

### Approach 2 — Sweep Line

**Intuition**
Create events: +1 at each start, -1 at each end. Sort and sweep, tracking the running count. The max count is the answer.

**Code**
```python
def minMeetingRooms(self, intervals):
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))
    events.sort()
    rooms = max_rooms = 0
    for _, delta in events:
        rooms += delta
        max_rooms = max(max_rooms, rooms)
    return max_rooms
```

**Complexity**
- Time: O(n log n). Space: O(n).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Min-Heap | O(n log n) | O(n) | Intuitive room tracking |
| Sweep Line | O(n log n) | O(n) | Event-based thinking |

## Key Takeaway

Meeting Rooms II teaches two powerful interval techniques: (1) min-heap for tracking "currently active" items ordered by expiration, and (2) sweep line for counting overlaps at any point. Both generalize to many scheduling problems.

## Related Problems

- [Meeting Rooms](../meeting-rooms/) — #252 — Overlap check
- [Merge Intervals](../merge-intervals/) — #56
- [Non-overlapping Intervals](../non-overlapping-intervals/) — #435
