# ============================================================================
# 150. Evaluate Reverse Polish Notation
# ============================================================================
# Baseline solution credit: Gregory Hogg
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================================

from typing import List
from math import ceil, floor


# ============================================================================
# Approach 1: Stack-Based Evaluation (If/Elif Chain)
# ============================================================================
# Walk through tokens left to right. Push numbers onto the stack.
# When an operator appears, pop two operands, compute, and push the result.
# Division truncates toward zero: use ceil for negative, floor for positive.
#
# Time:  O(n) — one pass through all tokens
# Space: O(n) — stack stores up to ~n/2 operands
# ============================================================================

class Solution:
    def stack_based_evaluation(self, tokens: List[str]) -> int:
        operand_stack: list[int] = []

        for token in tokens:
            if token in "+-*/":
                # Pop right operand first, then left (order matters for - and /)
                right_operand = operand_stack.pop()
                left_operand = operand_stack.pop()

                if token == "+":
                    operand_stack.append(left_operand + right_operand)
                elif token == "-":
                    operand_stack.append(left_operand - right_operand)
                elif token == "*":
                    operand_stack.append(left_operand * right_operand)
                else:
                    # Division truncates toward zero:
                    # Python's // floors toward -inf, so we handle sign manually
                    division_result = left_operand / right_operand
                    if division_result < 0:
                        operand_stack.append(ceil(division_result))   # e.g. -3.5 -> -3
                    else:
                        operand_stack.append(floor(division_result))  # e.g.  3.5 ->  3
            else:
                # Token is a number — convert and push
                operand_stack.append(int(token))

        # The single remaining element is the final result
        return operand_stack[0]


# ============================================================================
# Approach 2: Stack with Lambda Dispatch
# ============================================================================
# Replace the if/elif chain with a dictionary of operator -> lambda.
# Uses int(a / b) for truncation toward zero (works for both signs).
# More concise and easily extensible to additional operators.
#
# Time:  O(n) — one pass through all tokens
# Space: O(n) — stack stores up to ~n/2 operands
# ============================================================================

class Solution2:
    def stack_with_lambda_dispatch(self, tokens: List[str]) -> int:
        # Dispatch table: maps operator string to a two-argument function
        operator_dispatch = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: int(a / b),  # int() truncates toward zero
        }

        operand_stack: list[int] = []

        for token in tokens:
            if token in operator_dispatch:
                # Pop right operand first, then left
                right_operand = operand_stack.pop()
                left_operand = operand_stack.pop()

                # Look up the operator and apply it
                result = operator_dispatch[token](left_operand, right_operand)
                operand_stack.append(result)
            else:
                # Token is a number — convert and push
                operand_stack.append(int(token))

        # The single remaining element is the final result
        return operand_stack[0]


# ============================================================================
# LeetCode submission wrapper (uses Approach 1 — the baseline from Gregory Hogg)
# ============================================================================

class SolutionLeetCode:
    def evalRPN(self, tokens: List[str]) -> int:
        stk = []
        for t in tokens:
            if t in "+-*/":
                b, a = stk.pop(), stk.pop()

                if t == "+":
                    stk.append(a + b)
                elif t == "-":
                    stk.append(a - b)
                elif t == "*":
                    stk.append(a * b)
                else:
                    division = a / b
                    if division < 0:
                        stk.append(ceil(division))
                    else:
                        stk.append(floor(division))
            else:
                stk.append(int(t))

        return stk[0]

    # Time Complexity: O(n)
    # Space Complexity: O(n)
