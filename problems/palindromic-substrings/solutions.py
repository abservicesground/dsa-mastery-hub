# ============================================================
# Problem: Palindromic Substrings (LeetCode #647)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Expand Around Center ---
# Time: O(n²) | Space: O(1)
class ExpandAroundCenterSolution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def count_palindromes(left: int, right: int) -> int:
            """Count palindromes expanding from center."""
            total = 0
            while left >= 0 and right < len(s) and s[left] == s[right]:
                total += 1
                left -= 1
                right += 1
            return total

        for i in range(len(s)):
            count += count_palindromes(i, i)      # Odd-length
            count += count_palindromes(i, i + 1)   # Even-length

        return count


# --- Approach 2: Dynamic Programming ---
# Time: O(n²) | Space: O(n²)
class DPSolution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        count = 0

        # Single characters are palindromes
        for i in range(n):
            dp[i][i] = True
            count += 1

        # Check length 2
        for i in range(n - 1):
            if s[i] == s[i + 1]:
                dp[i][i + 1] = True
                count += 1

        # Check lengths 3 to n
        for length in range(3, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                if s[i] == s[j] and dp[i + 1][j - 1]:
                    dp[i][j] = True
                    count += 1

        return count


# --- Approach 3: Manacher's Algorithm ---
# Time: O(n) | Space: O(n)
class ManacherSolution:
    def countSubstrings(self, s: str) -> int:
        # Transform: insert separators to unify odd/even cases
        transformed = '^#' + '#'.join(s) + '#$'
        n = len(transformed)
        radii = [0] * n
        center = right = 0
        count = 0

        for i in range(1, n - 1):
            mirror = 2 * center - i
            if i < right:
                radii[i] = min(right - i, radii[mirror])
            while transformed[i + radii[i] + 1] == transformed[i - radii[i] - 1]:
                radii[i] += 1
            if i + radii[i] > right:
                center, right = i, i + radii[i]

        # Each radius r at a '#' position contributes r//2 palindromes
        # Each radius r at a char position contributes (r+1)//2 palindromes
        for i in range(1, n - 1):
            # Number of palindromes centered here in original string
            count += (radii[i] + 1) // 2 if transformed[i] != '#' else radii[i] // 2

        return count


# --- LeetCode Submission ---
class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        for i in range(len(s)):
            # Odd-length palindromes
            left, right = i, i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1
            # Even-length palindromes
            left, right = i, i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1
        return count
