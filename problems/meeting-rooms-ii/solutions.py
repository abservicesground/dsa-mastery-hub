# ============================================================
# Problem: Meeting Rooms II (LeetCode #253)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

import heapq

# --- Approach 1: Min-Heap ---
# Time: O(n log n) | Space: O(n)
class HeapSolution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        heap = []  # End times of active meetings
        for start, end in intervals:
            if heap and heap[0] <= start:
                heapq.heapreplace(heap, end)  # Reuse earliest-ending room
            else:
                heapq.heappush(heap, end)
        return len(heap)


# --- Approach 2: Sweep Line ---
# Time: O(n log n) | Space: O(n)
class SweepLineSolution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        events = []
        for start, end in intervals:
            events.append((start, 1))   # Meeting starts
            events.append((end, -1))    # Meeting ends
        events.sort()

        rooms = max_rooms = 0
        for _, delta in events:
            rooms += delta
            max_rooms = max(max_rooms, rooms)
        return max_rooms


# --- LeetCode Submission ---
class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        heap = []
        for start, end in intervals:
            if heap and heap[0] <= start:
                heapq.heapreplace(heap, end)
            else:
                heapq.heappush(heap, end)
        return len(heap)
