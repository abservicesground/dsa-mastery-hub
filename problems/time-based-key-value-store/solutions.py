# ============================================================
# Problem: Time Based Key-Value Store (LeetCode #981)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import defaultdict
import bisect

# --- Approach 1: HashMap + Binary Search ---
# Time: O(1) set, O(log n) get | Space: O(n)
class TimeMap:
    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        values = self.store[key]
        # Find rightmost entry with timestamp <= query
        idx = bisect.bisect_right(values, (timestamp, chr(127))) - 1
        return values[idx][1] if idx >= 0 else ""
