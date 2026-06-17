# Detect Squares (LeetCode #2013)

## Problem Statement

Design a data structure that supports adding points on a 2D plane and counting the number of ways to form axis-aligned squares with a given query point as one corner.

**Constraints:**
- point.length == 2
- 0 ≤ x, y ≤ 1000
- At most 3000 add calls and 3000 count calls

## Examples

**Example 1:**
```
Add points (3,10), (11,2), (3,2), (11,2)
count([11,10]) → 1 (square with (3,10), (11,2), (3,2))
count([14,8]) → 0
```

## Solutions

### Approach 1 — Counter with Diagonal Search

**Intuition**
For a query point (qx, qy), iterate over all points (px, py) that share the same x-coordinate (px == qx) with a different y-coordinate. The side length is |qy - py|. Check if the other two corners exist: (qx ± side, qy) and (qx ± side, py). Multiply counts for the two diagonal corners.

**Code**
```python
from collections import Counter, defaultdict

class DetectSquares:
    def __init__(self):
        self.point_count = Counter()
        self.x_coords = defaultdict(list)

    def add(self, point):
        self.point_count[tuple(point)] += 1
        self.x_coords[point[0]].append(point[1])

    def count(self, point):
        qx, qy = point
        result = 0
        for py in self.x_coords[qx]:
            if py == qy: continue
            side = abs(qy - py)
            # Check both left and right squares
            result += (self.point_count[(qx + side, qy)] *
                      self.point_count[(qx + side, py)])
            result += (self.point_count[(qx - side, qy)] *
                      self.point_count[(qx - side, py)])
        return result
```

**Complexity**
- Time: O(1) add, O(n) count. Space: O(n).

**When to use this approach**
- Best when: always — efficient with Counter for duplicates.

## Approach Comparison

| Approach | Time (count) | Space | Best For |
|----------|-------------|-------|----------|
| Counter + Diagonal | O(n) | O(n) | Only approach needed |

## Key Takeaway

For axis-aligned squares, fixing one side determines the other two corners. Using a Counter handles duplicate points naturally — the number of squares through two corners equals the product of the counts of the other two corners.

## Related Problems

- [Valid Sudoku](../valid-sudoku/) — #36 — Grid/coordinate reasoning
- [Set Matrix Zeroes](../set-matrix-zeroes/) — #73
