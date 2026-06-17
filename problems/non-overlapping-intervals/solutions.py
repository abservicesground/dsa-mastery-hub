# ============================================================
# Problem: Non-overlapping Intervals (LeetCode #435)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Greedy by End Time ---
# Time: O(n log n) | Space: O(1)
class GreedyByEndSolution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        # Sort by end time — classic interval scheduling
        intervals.sort(key=lambda x: x[1])
        removals = 0
        prev_end = float('-inf')

        for start, end in intervals:
            if start >= prev_end:
                # No overlap — keep this interval
                prev_end = end
            else:
                # Overlap — remove this interval (it ends later or equal)
                removals += 1

        return removals


# --- Approach 2: Greedy by Start Time ---
# Time: O(n log n) | Space: O(1)
class GreedyByStartSolution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        # Sort by start time
        intervals.sort()
        removals = 0
        prev_end = float('-inf')

        for start, end in intervals:
            if start >= prev_end:
                # No overlap — keep this interval
                prev_end = end
            else:
                # Overlap — remove the one with the later end time
                removals += 1
                prev_end = min(prev_end, end)  # Keep the one ending earlier

        return removals


# --- LeetCode Submission ---
class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        removals = 0
        prev_end = float('-inf')
        for start, end in intervals:
            if start >= prev_end:
                prev_end = end
            else:
                removals += 1
        return removals
