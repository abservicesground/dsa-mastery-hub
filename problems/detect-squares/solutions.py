# ============================================================
# Problem: Detect Squares (LeetCode #2013)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import Counter, defaultdict

# --- Approach 1: Counter with Diagonal Search ---
# Time: O(1) add, O(n) count | Space: O(n)
class DetectSquares:
    def __init__(self):
        self.point_count = Counter()
        self.x_coords = defaultdict(list)

    def add(self, point: list[int]) -> None:
        self.point_count[tuple(point)] += 1
        self.x_coords[point[0]].append(point[1])

    def count(self, point: list[int]) -> int:
        qx, qy = point
        result = 0
        for py in self.x_coords[qx]:
            if py == qy:
                continue
            side = abs(qy - py)
            # Check right square
            result += (self.point_count[(qx + side, qy)] *
                       self.point_count[(qx + side, py)])
            # Check left square
            result += (self.point_count[(qx - side, qy)] *
                       self.point_count[(qx - side, py)])
        return result
