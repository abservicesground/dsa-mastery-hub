# ============================================================
# Problem: Asteroid Collision (LeetCode #735)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Stack ---
# Time: O(n) | Space: O(n)
class StackSolution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for ast in asteroids:
            alive = True
            while alive and stack and ast < 0 < stack[-1]:
                if stack[-1] < -ast:
                    stack.pop()       # Top destroyed
                elif stack[-1] == -ast:
                    stack.pop()       # Both destroyed
                    alive = False
                else:
                    alive = False     # Current destroyed
            if alive:
                stack.append(ast)
        return stack


# --- LeetCode Submission ---
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for ast in asteroids:
            alive = True
            while alive and stack and ast < 0 < stack[-1]:
                if stack[-1] < -ast:
                    stack.pop()
                elif stack[-1] == -ast:
                    stack.pop()
                    alive = False
                else:
                    alive = False
            if alive:
                stack.append(ast)
        return stack
