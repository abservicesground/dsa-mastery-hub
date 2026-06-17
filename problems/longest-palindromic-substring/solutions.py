# ============================================================
# Problem: Longest Palindromic Substring (LeetCode #5)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Expand Around Center ---
# Time: O(n²) | Space: O(1)
class ExpandAroundCenterSolution:
    def longestPalindrome(self, s: str) -> str:
        def expand(left: int, right: int) -> str:
            """Expand outward while characters match."""
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # Return the palindrome (left+1 to right-1 inclusive)
            return s[left + 1:right]

        result = ""
        for i in range(len(s)):
            # Odd-length palindromes centered at i
            odd_palindrome = expand(i, i)
            if len(odd_palindrome) > len(result):
                result = odd_palindrome

            # Even-length palindromes centered between i and i+1
            even_palindrome = expand(i, i + 1)
            if len(even_palindrome) > len(result):
                result = even_palindrome

        return result


# --- Approach 2: Dynamic Programming ---
# Time: O(n²) | Space: O(n²)
class DPSolution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        if n <= 1:
            return s

        # dp[i][j] = True if s[i:j+1] is a palindrome
        dp = [[False] * n for _ in range(n)]
        start, max_length = 0, 1

        # Every single character is a palindrome
        for i in range(n):
            dp[i][i] = True

        # Check substrings of length 2
        for i in range(n - 1):
            if s[i] == s[i + 1]:
                dp[i][i + 1] = True
                start, max_length = i, 2

        # Check substrings of length 3 to n
        for length in range(3, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                # s[i..j] is palindrome if s[i]==s[j] and s[i+1..j-1] is palindrome
                if s[i] == s[j] and dp[i + 1][j - 1]:
                    dp[i][j] = True
                    if length > max_length:
                        start, max_length = i, length

        return s[start:start + max_length]


# --- Approach 3: Manacher's Algorithm ---
# Time: O(n) | Space: O(n)
class ManacherSolution:
    def longestPalindrome(self, s: str) -> str:
        # Transform: "abc" → "^#a#b#c#$" to handle even-length palindromes
        transformed = '^#' + '#'.join(s) + '#$'
        n = len(transformed)
        palindrome_radii = [0] * n  # Radius of palindrome centered at each position
        center = right_boundary = 0

        for i in range(1, n - 1):
            mirror = 2 * center - i  # Mirror of i around center

            if i < right_boundary:
                # Use previously computed info
                palindrome_radii[i] = min(right_boundary - i, palindrome_radii[mirror])

            # Expand around center i
            while transformed[i + palindrome_radii[i] + 1] == transformed[i - palindrome_radii[i] - 1]:
                palindrome_radii[i] += 1

            # Update center and right boundary if we've expanded past it
            if i + palindrome_radii[i] > right_boundary:
                center = i
                right_boundary = i + palindrome_radii[i]

        # Find the maximum radius and its center
        max_radius = max(palindrome_radii)
        max_center = palindrome_radii.index(max_radius)

        # Map back to original string indices
        original_start = (max_center - max_radius) // 2
        return s[original_start:original_start + max_radius]


# --- LeetCode Submission ---
class Solution:
    def longestPalindrome(self, s: str) -> str:
        def expand(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return s[left + 1:right]

        result = ""
        for i in range(len(s)):
            odd = expand(i, i)
            even = expand(i, i + 1)
            result = max(result, odd, even, key=len)
        return result
