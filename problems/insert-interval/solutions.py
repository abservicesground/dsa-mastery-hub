# ============================================================
# Problem: Insert Interval (LeetCode #57)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Linear Scan (Three Phases) ---
# Time: O(n) | Space: O(n) for output
class LinearScanSolution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result = []
        i = 0
        n = len(intervals)

        # Phase 1: Add all intervals that end before newInterval starts
        while i < n and intervals[i][1] < newInterval[0]:
            result.append(intervals[i])
            i += 1

        # Phase 2: Merge all overlapping intervals with newInterval
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1
        result.append(newInterval)

        # Phase 3: Add all remaining intervals
        while i < n:
            result.append(intervals[i])
            i += 1

        return result


# --- Approach 2: Binary Search + Merge ---
# Time: O(n) worst case | Space: O(n)
import bisect

class BinarySearchSolution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        if not intervals:
            return [newInterval]

        # Find where newInterval's start fits among interval starts
        starts = [iv[0] for iv in intervals]
        left_idx = bisect.bisect_left(starts, newInterval[0])

        # Find where newInterval's end fits among interval ends
        ends = [iv[1] for iv in intervals]
        right_idx = bisect.bisect_right(ends, newInterval[1])

        # Determine merged boundaries
        # Check if we need to extend merge left or right
        if left_idx > 0 and intervals[left_idx - 1][1] >= newInterval[0]:
            left_idx -= 1
        if right_idx < len(intervals) and intervals[right_idx][0] <= newInterval[1]:
            right_idx += 1

        # Build merged interval from all overlapping ones
        merge_start = newInterval[0]
        merge_end = newInterval[1]
        if left_idx < len(intervals) and left_idx < right_idx:
            merge_start = min(merge_start, intervals[left_idx][0])
            merge_end = max(merge_end, intervals[right_idx - 1][1])

        return intervals[:left_idx] + [[merge_start, merge_end]] + intervals[right_idx:]


# --- LeetCode Submission ---
class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result = []
        i = 0
        n = len(intervals)
        while i < n and intervals[i][1] < newInterval[0]:
            result.append(intervals[i])
            i += 1
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1
        result.append(newInterval)
        while i < n:
            result.append(intervals[i])
            i += 1
        return result
