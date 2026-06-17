# Interval List Intersections (LeetCode #986)

## Problem Statement

Given two sorted lists of disjoint intervals, return their intersection.

## Solutions

### Approach 1 — Two Pointers

**Code**
```python
def intervalIntersection(self, firstList, secondList):
    i = j = 0
    result = []
    while i < len(firstList) and j < len(secondList):
        lo = max(firstList[i][0], secondList[j][0])
        hi = min(firstList[i][1], secondList[j][1])
        if lo <= hi:
            result.append([lo, hi])
        if firstList[i][1] < secondList[j][1]:
            i += 1
        else:
            j += 1
    return result
```

**Complexity**
- Time: O(m + n). Space: O(1) extra.

## Related Problems
- [Merge Intervals](../merge-intervals/) — #56
- [Insert Interval](../insert-interval/) — #57
