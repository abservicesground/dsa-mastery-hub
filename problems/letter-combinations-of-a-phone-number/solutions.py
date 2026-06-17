# ============================================================
# Problem: Letter Combinations of a Phone Number (LeetCode #17)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Backtracking ---
# Time: O(4^n) where n is digits length | Space: O(n) recursion depth
class BacktrackingSolution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        phone_map = {
            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
        }
        result = []

        def backtrack(index: int, current: list[str]):
            if index == len(digits):
                result.append(''.join(current))
                return
            for letter in phone_map[digits[index]]:
                current.append(letter)
                backtrack(index + 1, current)
                current.pop()  # Undo choice

        backtrack(0, [])
        return result


# --- Approach 2: Iterative (BFS-style) ---
# Time: O(4^n) | Space: O(4^n)
class IterativeSolution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        phone_map = {
            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
        }
        combinations = ['']

        for digit in digits:
            new_combinations = []
            for combo in combinations:
                for letter in phone_map[digit]:
                    new_combinations.append(combo + letter)
            combinations = new_combinations

        return combinations


# --- LeetCode Submission ---
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []
        phone = {'2':'abc','3':'def','4':'ghi','5':'jkl',
                 '6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}
        result = []
        def backtrack(i, cur):
            if i == len(digits):
                result.append(''.join(cur))
                return
            for c in phone[digits[i]]:
                cur.append(c)
                backtrack(i + 1, cur)
                cur.pop()
        backtrack(0, [])
        return result
