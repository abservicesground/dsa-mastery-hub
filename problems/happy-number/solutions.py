# ============================================================
# Problem: Happy Number (LeetCode #202)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Hash Set (Cycle Detection) ---
# Time: O(k * log n) | Space: O(k)
class HashSetSolution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            n = sum(int(d) ** 2 for d in str(n))
        return n == 1


# --- Approach 2: Floyd's Cycle Detection ---
# Time: O(k * log n) | Space: O(1)
class FloydSolution:
    def isHappy(self, n: int) -> bool:
        def next_num(num):
            return sum(int(d) ** 2 for d in str(num))

        slow = n
        fast = next_num(n)
        while fast != 1 and slow != fast:
            slow = next_num(slow)
            fast = next_num(next_num(fast))
        return fast == 1


# --- LeetCode Submission ---
class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            n = sum(int(d) ** 2 for d in str(n))
        return n == 1
