"""
Word Break — LeetCode #139 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches: BFS graph traversal, standard DP,
and Trie-optimized DP.
"""

from collections import deque


# ==============================================================================
# Approach 1: BFS (Breadth-First Search)
# ==============================================================================
# Time:  O(n^2 * m) — n nodes, each explores up to n edges, substring hash O(m)
# Space: O(n)       — queue and visited set store at most n indices

class BFSSolution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        word_set = set(wordDict)  # O(1) lookups for substring matching
        queue = deque([0])        # start BFS from index 0
        visited = set()           # avoid revisiting the same index

        while queue:
            start = queue.popleft()

            # Skip if we've already explored from this index
            if start in visited:
                continue
            visited.add(start)

            # Try every possible end position to form a word
            for end in range(start + 1, len(s) + 1):
                if s[start:end] in word_set:
                    # If we've reached the end of the string, it's segmentable
                    if end == len(s):
                        return True
                    queue.append(end)

        return False


# ==============================================================================
# Approach 2: Dynamic Programming
# ==============================================================================
# Time:  O(n^2 * m) — two nested loops over string, substring hash check O(m)
# Space: O(n)       — dp array of size n + 1

class DPSolution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        word_set = set(wordDict)
        n = len(s)

        # dp[i] = True if s[0:i] can be segmented into dictionary words
        dp = [False] * (n + 1)
        dp[0] = True  # empty string is always segmentable

        for i in range(1, n + 1):
            for j in range(i):
                # If s[0:j] is segmentable and s[j:i] is a dictionary word
                if dp[j] and s[j:i] in word_set:
                    dp[i] = True
                    break  # no need to check other j values for this i

        return dp[n]


# ==============================================================================
# Approach 3: Trie + Dynamic Programming
# ==============================================================================
# Time:  O(n * L) — for each position, walk trie at most L steps (max word length)
# Space: O(sum of word lengths) — trie storage + dp array O(n)

class TrieDPSolution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        # Build a trie (nested dictionaries) from all dictionary words
        trie = {}
        for word in wordDict:
            node = trie
            for char in word:
                node = node.setdefault(char, {})  # create child node if absent
            node['#'] = True  # sentinel marking end of a complete word

        n = len(s)
        # dp[i] = True if s[0:i] can be segmented into dictionary words
        dp = [False] * (n + 1)
        dp[0] = True  # empty prefix is always reachable

        for i in range(n):
            # Only explore from reachable positions
            if not dp[i]:
                continue

            # Walk the trie character by character starting from s[i]
            node = trie
            for j in range(i, n):
                if s[j] not in node:
                    break  # no dictionary word starts with s[i:j+1]
                node = node[s[j]]
                # If we've completed a dictionary word, mark the end position
                if '#' in node:
                    dp[j + 1] = True

        return dp[n]


# ==============================================================================
# LeetCode submission (uses the standard DP approach for clarity)
# ==============================================================================

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        word_set = set(wordDict)
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(1, n + 1):
            for j in range(i):
                if dp[j] and s[j:i] in word_set:
                    dp[i] = True
                    break
        return dp[n]
