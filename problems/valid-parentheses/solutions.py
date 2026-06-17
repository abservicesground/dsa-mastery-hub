"""
Valid Parentheses — LeetCode #20 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approach variants, both using a stack.
"""


# ==============================================================================
# Approach 1: Stack with Hash Map
# ==============================================================================
# Time:  O(n) — single pass through the string; each operation is O(1)
# Space: O(n) — stack can hold up to n characters in the worst case

class StackWithHashMapSolution:
    def isValid(self, s: str) -> bool:
        # Map each closer to its corresponding opener for O(1) match checks
        hashmap = {")": "(", "}": "{", "]": "["}
        stk = []

        for c in s:
            if c not in hashmap:
                # Character is an opener — push it onto the stack
                stk.append(c)
            else:
                # Character is a closer — need a matching opener on top of stack
                if not stk:
                    return False  # no opener available
                popped = stk.pop()
                if popped != hashmap[c]:
                    return False  # opener doesn't match this closer
        # Valid only if every opener has been matched (stack is empty)
        return not stk


# ==============================================================================
# Approach 2: Stack with Direct Matching (No Hash Map)
# ==============================================================================
# Time:  O(n) — same single-pass traversal as Approach 1
# Space: O(n) — stack usage is identical; avoids the small hash map

class StackDirectMatchSolution:
    def isValid(self, s: str) -> bool:
        stk = []

        for c in s:
            if c in "({[":
                # Character is an opener — push it onto the stack
                stk.append(c)
            else:
                # Character is a closer — check for a matching opener
                if not stk:
                    return False  # stack empty, no opener to match
                popped = stk.pop()
                # Verify the popped opener matches the current closer
                if (c == ")" and popped != "(") or \
                   (c == "]" and popped != "[") or \
                   (c == "}" and popped != "{"):
                    return False  # mismatched bracket pair
        # Valid only if all openers have been consumed
        return not stk


# ==============================================================================
# LeetCode submission (uses the hash map approach)
# ==============================================================================

class Solution:
    def isValid(self, s: str) -> bool:
        hashmap = {")": "(", "}": "{", "]": "["}
        stk = []
        for c in s:
            if c not in hashmap:
                stk.append(c)
            else:
                if not stk:
                    return False
                popped = stk.pop()
                if popped != hashmap[c]:
                    return False
        return not stk
