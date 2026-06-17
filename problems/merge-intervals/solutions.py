# Problem: 56. Merge Intervals
# Link: https://leetcode.com/problems/merge-intervals/
# Original baseline credit: Gregory Hogg (@gahogg)

from typing import List


# ============================================================================
# Approach 1: Sort and Merge (New List) — O(n log n) time, O(n) space
# ============================================================================

class SortAndMerge:
    """
    Sort intervals by start value, then sweep left to right.
    If the current interval overlaps the last merged one, extend it;
    otherwise, start a new merged interval.
    """

    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda pair: pair[0])  # sort by start value

        merged = [intervals[0]]                   # seed with the first interval

        for start, end in intervals[1:]:
            last_end = merged[-1][1]              # end of the most recent merged interval

            if start <= last_end:                 # overlap → extend the current group
                merged[-1][1] = max(last_end, end)
            else:                                 # gap → start a new group
                merged.append([start, end])

        return merged


# ============================================================================
# Approach 2: Sort and Merge In-Place — O(n log n) time, O(1) space
# ============================================================================

class SortAndMergeInPlace:
    """
    Same logic as Approach 1, but writes merged intervals back into the
    input array to avoid allocating a separate result list.  A 'write'
    pointer tracks the position of the last merged interval.
    """

    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda pair: pair[0])  # sort in-place by start value

        write = 0                                 # position of the last merged interval

        for i in range(1, len(intervals)):
            if intervals[i][0] <= intervals[write][1]:   # overlap with current group
                # extend the merged interval's end if needed
                intervals[write][1] = max(intervals[write][1], intervals[i][1])
            else:                                         # no overlap → advance write pointer
                write += 1
                intervals[write] = intervals[i]           # place new group at write position

        return intervals[:write + 1]              # only keep the merged portion
