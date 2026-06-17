"""
Longest Substring Without Repeating Characters — LeetCode #3 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from brute force to optimal.
"""


# ==============================================================================
# Approach 1: Brute Force
# ==============================================================================
# Time:  O(n^3) — two nested loops plus an O(n) membership check on each slice
# Space: O(n)   — the slice s[i:j] creates a temporary string up to length n

class BruteForceSolution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        for i in range(len(s)):
            for j in range(i, len(s)):
                if s[j] in s[i:j]:  # duplicate found — no point extending further
                    break
                max_length = max(max_length, j - i + 1)
        return max_length


# ==============================================================================
# Approach 2: Sliding Window with Set
# ==============================================================================
# Time:  O(n) — each character is added and removed from the set at most once
# Space: O(min(n, m)) — where m is the charset size (128 for ASCII)

class SlidingWindowSetSolution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0
        char_set = set()  # tracks characters currently inside the window

        for right in range(len(s)):
            # Shrink window from the left until the duplicate is removed
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1

            char_set.add(s[right])  # expand window to include s[right]
            window_size = right - left + 1
            longest = max(longest, window_size)

        return longest


# ==============================================================================
# Approach 3: Sliding Window with Hash Map (Optimized Jump)
# ==============================================================================
# Time:  O(n) — single pass; left pointer jumps directly past duplicates
# Space: O(min(n, m)) — hash map stores at most one entry per distinct character

class SlidingWindowHashMapSolution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0
        char_index = {}  # character -> its most recent index in the string

        for right in range(len(s)):
            # If this character was seen before AND its previous position is
            # within the current window, jump left past that previous position.
            if s[right] in char_index and char_index[s[right]] >= left:
                left = char_index[s[right]] + 1

            char_index[s[right]] = right  # record/update the latest index
            longest = max(longest, right - left + 1)

        return longest


# ==============================================================================
# LeetCode submission (uses the optimized hash map approach)
# ==============================================================================

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0
        char_index = {}
        for right in range(len(s)):
            if s[right] in char_index and char_index[s[right]] >= left:
                left = char_index[s[right]] + 1
            char_index[s[right]] = right
            longest = max(longest, right - left + 1)
        return longest
