# ============================================================
# Problem: Maximum Number of Balloons (LeetCode #1189)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import Counter

# --- Approach 1: Character Counting ---
# Time: O(n) | Space: O(1)
class CountingSolution:
    def maxNumberOfBalloons(self, text: str) -> int:
        count = Counter(text)
        # "balloon" needs: b=1, a=1, l=2, o=2, n=1
        return min(
            count['b'],
            count['a'],
            count['l'] // 2,  # Need 2 l's per "balloon"
            count['o'] // 2,  # Need 2 o's per "balloon"
            count['n']
        )


# --- LeetCode Submission ---
class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        count = Counter(text)
        return min(count['b'], count['a'], count['l'] // 2, count['o'] // 2, count['n'])
