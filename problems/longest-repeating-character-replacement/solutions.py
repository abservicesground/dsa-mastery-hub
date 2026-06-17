# =============================================================================
# 424. Longest Repeating Character Replacement
# =============================================================================
# Baseline solutions by Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
#
# Additional approaches, inline commentary, and trade-off analysis
# added as part of the DSA Mastery Hub project.
# =============================================================================


# -----------------------------------------------------------------------------
# Approach 1: Sliding Window with max(counts) Recalculation — O(n) time, O(1) space
# -----------------------------------------------------------------------------
# Expand the window by advancing r. When the number of characters to replace
# (window_length - max_frequency) exceeds k, shrink from the left until valid.
# max(counts) is recalculated each time for exact correctness.

class SlidingWindowMaxCountsSolution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        l = 0
        counts = [0] * 26  # frequency of each letter in the current window

        for r in range(len(s)):
            counts[ord(s[r]) - 65] += 1  # add right character to window

            # Shrink window while replacements needed exceed k
            # Replacements needed = window_length - count_of_most_frequent_char
            while (r - l + 1) - max(counts) > k:
                counts[ord(s[l]) - 65] -= 1  # remove left character from window
                l += 1

            # Window is now valid; update best answer
            longest = max(longest, r - l + 1)

        return longest


# -----------------------------------------------------------------------------
# Approach 2: Sliding Window with Running max_count — O(n) time, O(1) space
# -----------------------------------------------------------------------------
# Instead of recalculating max(counts) each step, maintain a running high-water
# mark max_count. It never decreases: when the window shrinks, max_count may
# become stale (larger than the true max frequency), but this only prevents
# the window from growing — it never produces a wrong answer. The window can
# only grow when a character genuinely exceeds the previous best frequency,
# which is exactly when a longer valid window becomes possible.

class SlidingWindowRunningMaxSolution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        l = 0
        max_count = 0       # highest frequency any single character has reached
        counts = [0] * 26   # frequency of each letter in the current window

        for r in range(len(s)):
            counts[ord(s[r]) - 65] += 1  # add right character to window

            # Update high-water mark (only increases, never decreases)
            max_count = max(max_count, counts[ord(s[r]) - 65])

            # If window is invalid, shrink by exactly one from the left.
            # Using 'if' instead of 'while' because max_count never decreases,
            # so the window shrinks by at most one per expansion step.
            if (r - l + 1) - max_count > k:
                counts[ord(s[l]) - 65] -= 1  # remove left character
                l += 1

            # Window is valid (or was shrunk to maintain best-seen size)
            longest = max(longest, r - l + 1)

        return longest
