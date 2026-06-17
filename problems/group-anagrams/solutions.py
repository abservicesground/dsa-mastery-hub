"""
Group Anagrams — LeetCode #49 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches, progressing from intuitive to optimal.
"""

from typing import List
from collections import defaultdict


# ==============================================================================
# Approach 1: Sorted Key
# ==============================================================================
# Time:  O(n * m log m) — sort each of n strings of length m
# Space: O(n * m)       — dictionary stores all n strings plus their sorted keys

class SortedKeySolution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = defaultdict(list)

        for s in strs:
            # Sorting the characters produces a canonical form:
            # all anagrams of a string sort to the same sequence.
            key = ''.join(sorted(s))
            ans[key].append(s)

        return list(ans.values())


# ==============================================================================
# Approach 2: Character Count Key (Optimal)
# ==============================================================================
# Time:  O(n * m) — single pass through each string to build a 26-slot count
# Space: O(n * m) — dictionary stores all n strings; keys are O(1) each

class CharacterCountSolution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_dict = defaultdict(list)

        for s in strs:
            # Build a frequency array for the 26 lowercase letters.
            # Two strings are anagrams iff their frequency arrays are identical.
            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] += 1

            # Tuples are hashable and can serve as dictionary keys;
            # lists cannot, so we convert before using as a key.
            key = tuple(count)
            anagrams_dict[key].append(s)

        return list(anagrams_dict.values())


# ==============================================================================
# LeetCode submission (uses the optimal character count approach)
# ==============================================================================

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_dict = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] += 1
            anagrams_dict[tuple(count)].append(s)
        return list(anagrams_dict.values())
