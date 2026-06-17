# ============================================================
# Problem: Is Subsequence (LeetCode #392)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import defaultdict
import bisect

# --- Approach 1: Two Pointers ---
# Time: O(n) | Space: O(1)
class TwoPointerSolution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0  # Pointer into s
        for char in t:
            if i < len(s) and char == s[i]:
                i += 1
        return i == len(s)


# --- Approach 2: Binary Search (Follow-up for many queries) ---
# Time: O(m log n) per query, O(n) preprocess | Space: O(n)
class BinarySearchSolution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # Preprocess: map each char to sorted list of indices in t
        index_map = defaultdict(list)
        for i, c in enumerate(t):
            index_map[c].append(i)

        prev = -1  # Last matched index in t
        for c in s:
            if c not in index_map:
                return False
            positions = index_map[c]
            # Find first position > prev
            idx = bisect.bisect_right(positions, prev)
            if idx == len(positions):
                return False
            prev = positions[idx]
        return True


# --- LeetCode Submission ---
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0
        for char in t:
            if i < len(s) and char == s[i]:
                i += 1
        return i == len(s)
