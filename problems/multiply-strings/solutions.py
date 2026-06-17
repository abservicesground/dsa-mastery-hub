# ============================================================
# Problem: Multiply Strings (LeetCode #43)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Grade-School Multiplication ---
# Time: O(m * n) | Space: O(m + n)
class GradeSchoolSolution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        result = [0] * (m + n)

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                product = int(num1[i]) * int(num2[j])
                pos1, pos2 = i + j, i + j + 1
                total = product + result[pos2]
                result[pos2] = total % 10
                result[pos1] += total // 10

        result_str = ''.join(map(str, result)).lstrip('0')
        return result_str or "0"


# --- LeetCode Submission ---
class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        m, n = len(num1), len(num2)
        result = [0] * (m + n)
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                product = int(num1[i]) * int(num2[j])
                pos1, pos2 = i + j, i + j + 1
                total = product + result[pos2]
                result[pos2] = total % 10
                result[pos1] += total // 10
        return ''.join(map(str, result)).lstrip('0') or "0"
