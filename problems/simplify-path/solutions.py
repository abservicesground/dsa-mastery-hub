# ============================================================
# Problem: Simplify Path (LeetCode #71)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class StackSolution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        for part in path.split('/'):
            if part == '..':
                if stack: stack.pop()
            elif part and part != '.':
                stack.append(part)
        return '/' + '/'.join(stack)

class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        for part in path.split('/'):
            if part == '..':
                if stack: stack.pop()
            elif part and part != '.':
                stack.append(part)
        return '/' + '/'.join(stack)
