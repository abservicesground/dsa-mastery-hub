# ============================================================
# Problem: Ransom Note (LeetCode #383)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import Counter

# --- Approach 1: Counter Subtraction ---
# Time: O(m + n) | Space: O(1)
class CounterSolution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # Counter subtraction keeps only positive counts
        # If empty after subtraction, magazine has enough of every letter
        return not (Counter(ransomNote) - Counter(magazine))


# --- Approach 2: Array Counting ---
# Time: O(m + n) | Space: O(1)
class ArraySolution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        counts = [0] * 26
        for c in magazine:
            counts[ord(c) - ord('a')] += 1
        for c in ransomNote:
            idx = ord(c) - ord('a')
            counts[idx] -= 1
            if counts[idx] < 0:
                return False
        return True


# --- LeetCode Submission ---
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        return not (Counter(ransomNote) - Counter(magazine))
