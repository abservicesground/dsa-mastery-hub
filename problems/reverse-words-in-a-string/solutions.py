# ============================================================
# Problem: Reverse Words in a String (LeetCode #151)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class Solution:
    def reverseWords(self, s: str) -> str:
        return ' '.join(s.split()[::-1])
