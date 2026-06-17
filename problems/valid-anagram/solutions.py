"""
Valid Anagram — LeetCode #242 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from sorting to optimal fixed array.
"""

from collections import Counter


# ==============================================================================
# Approach 1: Sorting
# ==============================================================================
# Time:  O(n log n) — sorting dominates; comparison is O(n)
# Space: O(n)       — sorted() creates a new list of n characters

class SortingSolution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Different lengths can never be anagrams
        if len(s) != len(t):
            return False
        # Sort both strings and compare their canonical forms
        return sorted(s) == sorted(t)


# ==============================================================================
# Approach 2: Hash Map / Counter
# ==============================================================================
# Time:  O(n) — one pass to build each Counter, O(1) to compare (at most 26 keys)
# Space: O(n) — Counter stores character frequencies (at most 26 distinct entries)

class CounterSolution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Early exit: different lengths mean different frequencies
        if len(s) != len(t):
            return False
        # Build frequency maps and compare them directly
        s_counts = Counter(s)
        t_counts = Counter(t)
        return s_counts == t_counts


# ==============================================================================
# Approach 3: Fixed Array — 26 Slots (Optimal)
# ==============================================================================
# Time:  O(n) — single pass through both strings, plus O(1) scan of 26-element array
# Space: O(1) — array is always exactly 26 integers regardless of input size

class FixedArraySolution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Different lengths can never be anagrams
        if len(s) != len(t):
            return False

        # One slot per lowercase letter: increment for s, decrement for t
        counts = [0] * 26
        for i in range(len(s)):
            counts[ord(s[i]) - ord('a')] += 1  # character from s adds to count
            counts[ord(t[i]) - ord('a')] -= 1  # character from t subtracts from count

        # If all counts are zero, every character appeared equally in both strings
        return all(c == 0 for c in counts)


# ==============================================================================
# LeetCode submission (uses the optimal fixed-array approach)
# ==============================================================================

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts = [0] * 26
        for i in range(len(s)):
            counts[ord(s[i]) - ord('a')] += 1
            counts[ord(t[i]) - ord('a')] -= 1
        return all(c == 0 for c in counts)
