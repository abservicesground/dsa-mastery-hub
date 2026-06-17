# ============================================================
# Problem: Baseball Game (LeetCode #682)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Stack Simulation ---
# Time: O(n) | Space: O(n)
class StackSolution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []
        for op in operations:
            if op == "C":
                stack.pop()  # Remove last valid score
            elif op == "D":
                stack.append(stack[-1] * 2)  # Double the last score
            elif op == "+":
                stack.append(stack[-1] + stack[-2])  # Sum of last two
            else:
                stack.append(int(op))  # Record new score
        return sum(stack)


# --- LeetCode Submission ---
class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []
        for op in operations:
            if op == "C":
                stack.pop()
            elif op == "D":
                stack.append(stack[-1] * 2)
            elif op == "+":
                stack.append(stack[-1] + stack[-2])
            else:
                stack.append(int(op))
        return sum(stack)
