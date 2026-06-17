"""
Minimum Window Substring -- LeetCode #76 (Hard)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: standard sliding window with two counters
and an optimized variant using a filtered index list for sparse targets.
"""

from typing import List
from collections import Counter


# ==============================================================================
# Approach 1: Sliding Window with Two Counters (Standard)
# ==============================================================================
# Time:  O(m + n) -- each character in s visited at most twice (by left and right)
# Space: O(m + n) -- counter maps bounded by alphabet size in practice

class TwoCounterSolution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        # Count required frequency of each character in t
        need = Counter(t)
        window = {}  # current window character frequencies

        required = len(need)  # number of distinct chars we must satisfy
        formed = 0            # number of distinct chars currently satisfied

        best_len = float('inf')  # length of the best (smallest) valid window
        best_left = 0            # starting index of the best window
        left = 0                 # left boundary of the sliding window

        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1  # expand: add right char

            # If this character's count now matches what we need, mark it satisfied
            if char in need and window[char] == need[char]:
                formed += 1

            # Contract the window from the left while all requirements are met
            while formed == required:
                # Check if this valid window is the smallest so far
                window_size = right - left + 1
                if window_size < best_len:
                    best_len = window_size
                    best_left = left

                # Remove the leftmost character from the window
                leaving = s[left]
                window[leaving] -= 1

                # If removing it breaks a requirement, decrement formed
                if leaving in need and window[leaving] < need[leaving]:
                    formed -= 1

                left += 1  # shrink window from the left

        # Return the smallest valid window, or empty string if none found
        return "" if best_len == float('inf') else s[best_left:best_left + best_len]


# ==============================================================================
# Approach 2: Sliding Window with Filtered Index List
# ==============================================================================
# Time:  O(m + n) -- same worst case, but faster in practice when t is sparse
# Space: O(m + n) -- filtered list can hold up to m entries

class FilteredIndexSolution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need = Counter(t)
        required = len(need)

        # Pre-filter: only keep positions in s that contain characters from t
        # This avoids processing irrelevant characters in the inner loop
        filtered = [(i, ch) for i, ch in enumerate(s) if ch in need]

        window = {}
        formed = 0
        best_len = float('inf')
        best_left = 0
        left = 0  # pointer into the filtered list (not into s directly)

        for right in range(len(filtered)):
            char = filtered[right][1]
            window[char] = window.get(char, 0) + 1

            # Check if this character's requirement is now fully met
            if window[char] == need[char]:
                formed += 1

            # Contract using the filtered list while the window is valid
            while formed == required:
                # The actual window in s spans from filtered[left] to filtered[right]
                start_idx = filtered[left][0]
                end_idx = filtered[right][0]
                window_size = end_idx - start_idx + 1

                if window_size < best_len:
                    best_len = window_size
                    best_left = start_idx

                # Remove the leftmost relevant character from the window
                leaving = filtered[left][1]
                window[leaving] -= 1
                if window[leaving] < need[leaving]:
                    formed -= 1

                left += 1  # advance left pointer in the filtered list

        return "" if best_len == float('inf') else s[best_left:best_left + best_len]


# ==============================================================================
# LeetCode submission (uses the standard two-counter approach)
# ==============================================================================

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need = Counter(t)
        window = {}
        required = len(need)
        formed = 0

        best_len = float('inf')
        best_left = 0
        left = 0

        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1

            if char in need and window[char] == need[char]:
                formed += 1

            while formed == required:
                window_size = right - left + 1
                if window_size < best_len:
                    best_len = window_size
                    best_left = left

                leaving = s[left]
                window[leaving] -= 1
                if leaving in need and window[leaving] < need[leaving]:
                    formed -= 1
                left += 1

        return "" if best_len == float('inf') else s[best_left:best_left + best_len]
