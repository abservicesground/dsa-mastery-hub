# ============================================================
# Problem: Permutation in String (LeetCode #567)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import Counter

# --- Approach 1: Sliding Window with Counter Comparison ---
# Time: O(n * 26) ≈ O(n) | Space: O(1) — fixed-size counters
class SlidingWindowCounterSolution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_count = Counter(s1)
        window_count = Counter(s2[:len(s1)])

        if s1_count == window_count:
            return True

        for i in range(len(s1), len(s2)):
            # Add new character to window
            window_count[s2[i]] += 1
            # Remove old character from window
            old_char = s2[i - len(s1)]
            window_count[old_char] -= 1
            if window_count[old_char] == 0:
                del window_count[old_char]

            if s1_count == window_count:
                return True

        return False


# --- Approach 2: Sliding Window with Matches Count ---
# Time: O(n) | Space: O(1)
class SlidingWindowMatchesSolution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_count = [0] * 26
        window_count = [0] * 26

        for c in s1:
            s1_count[ord(c) - ord('a')] += 1
        for c in s2[:len(s1)]:
            window_count[ord(c) - ord('a')] += 1

        # Count how many of 26 characters have matching frequencies
        matches = sum(1 for i in range(26) if s1_count[i] == window_count[i])

        for i in range(len(s1), len(s2)):
            if matches == 26:
                return True

            # Add new character
            idx = ord(s2[i]) - ord('a')
            window_count[idx] += 1
            if window_count[idx] == s1_count[idx]:
                matches += 1
            elif window_count[idx] == s1_count[idx] + 1:
                matches -= 1

            # Remove old character
            idx = ord(s2[i - len(s1)]) - ord('a')
            window_count[idx] -= 1
            if window_count[idx] == s1_count[idx]:
                matches += 1
            elif window_count[idx] == s1_count[idx] - 1:
                matches -= 1

        return matches == 26


# --- LeetCode Submission ---
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        s1_count = Counter(s1)
        window = Counter(s2[:len(s1)])
        if s1_count == window:
            return True
        for i in range(len(s1), len(s2)):
            window[s2[i]] += 1
            old = s2[i - len(s1)]
            window[old] -= 1
            if window[old] == 0:
                del window[old]
            if s1_count == window:
                return True
        return False
