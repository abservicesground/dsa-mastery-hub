# Minimum Number of Arrows to Burst Balloons (LeetCode #452)

## Problem Statement

Balloons are represented as intervals [xstart, xend]. An arrow at x bursts all balloons where xstart ≤ x ≤ xend. Find the minimum number of arrows needed.

## Solutions

### Approach 1 — Greedy (Sort by End)

**Intuition**
Sort by end coordinate. Greedily shoot at the end of the first unbursted balloon — this maximizes overlap.

**Code**
```python
def findMinArrowShots(self, points):
    points.sort(key=lambda x: x[1])
    arrows = 1
    end = points[0][1]
    for s, e in points[1:]:
        if s > end:
            arrows += 1
            end = e
    return arrows
```

**Complexity**
- Time: O(n log n). Space: O(1).

## Related Problems
- [Non-overlapping Intervals](../non-overlapping-intervals/) — #435
- [Merge Intervals](../merge-intervals/) — #56
