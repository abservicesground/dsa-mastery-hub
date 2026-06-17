# 150. Evaluate Reverse Polish Notation

## Problem Statement

Given an array of string `tokens` representing an arithmetic expression in **Reverse Polish Notation** (postfix notation), evaluate the expression and return the integer result.

- Valid operators are `+`, `-`, `*`, and `/`.
- Each operand may be an integer or another expression.
- Division between two integers truncates **toward zero**.
- The expression is guaranteed to be valid and will always produce a result.

**Constraints:**

- `1 <= tokens.length <= 10^4`
- Each token is either an operator (`+`, `-`, `*`, `/`) or an integer in the range `[-200, 200]`.
- The expression is always valid (no malformed input).
- Division by zero does not occur.
- The result and all intermediate values fit in a **32-bit signed integer**.
- Division truncates toward zero (e.g., `7 / -2 = -3`, not `-4`).

---

## Examples

### Example 1

```
Input:  tokens = ["2", "1", "+", "3", "*"]
Output: 9

Stack trace:
  Token "2"  -> push 2           -> stack: [2]
  Token "1"  -> push 1           -> stack: [2, 1]
  Token "+"  -> pop 1, 2 => 2+1=3 -> stack: [3]
  Token "3"  -> push 3           -> stack: [3, 3]
  Token "*"  -> pop 3, 3 => 3*3=9 -> stack: [9]

Result: 9
Explanation: ((2 + 1) * 3) = 9
```

### Example 2

```
Input:  tokens = ["4", "13", "5", "/", "+"]
Output: 6

Stack trace:
  Token "4"   -> push 4             -> stack: [4]
  Token "13"  -> push 13            -> stack: [4, 13]
  Token "5"   -> push 5             -> stack: [4, 13, 5]
  Token "/"   -> pop 5, 13 => 13/5=2 -> stack: [4, 2]
  Token "+"   -> pop 2, 4 => 4+2=6  -> stack: [6]

Result: 6
Explanation: (4 + (13 / 5)) = 6
```

### Example 3

```
Input:  tokens = ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]
Output: 22

Stack trace:
  Token "10"  -> push 10                    -> stack: [10]
  Token "6"   -> push 6                     -> stack: [10, 6]
  Token "9"   -> push 9                     -> stack: [10, 6, 9]
  Token "3"   -> push 3                     -> stack: [10, 6, 9, 3]
  Token "+"   -> pop 3, 9 => 9+3=12         -> stack: [10, 6, 12]
  Token "-11" -> push -11                   -> stack: [10, 6, 12, -11]
  Token "*"   -> pop -11, 12 => 12*(-11)=-132 -> stack: [10, 6, -132]
  Token "/"   -> pop -132, 6 => 6/(-132)=0  -> stack: [10, 0]
  Token "*"   -> pop 0, 10 => 10*0=0        -> stack: [0]
  Token "17"  -> push 17                    -> stack: [0, 17]
  Token "+"   -> pop 17, 0 => 0+17=17       -> stack: [17]
  Token "5"   -> push 5                     -> stack: [17, 5]
  Token "+"   -> pop 5, 17 => 17+5=22       -> stack: [22]

Result: 22
```

---

## Solutions

### Approach 1: Stack-Based Evaluation (If/Elif Chain)

#### Intuition

Reverse Polish Notation is purpose-built for stack evaluation. Every time we see a number, we push it. Every time we see an operator, we pop two operands, apply the operator, and push the result back. When we finish, the single remaining element is the answer.

The only subtlety is **division truncating toward zero** -- Python's `//` operator floors toward negative infinity, so for negative results we must use `math.ceil` instead of `math.floor`.

#### Algorithm

1. Initialize an empty stack.
2. Iterate through each token:
   - If the token is an operator (`+`, `-`, `*`, `/`):
     - Pop the top two values (`b` first, then `a` -- order matters for `-` and `/`).
     - Compute `a <op> b`, truncating division toward zero.
     - Push the result.
   - Otherwise the token is a number -- convert to `int` and push.
3. Return the sole element remaining on the stack.

#### Code

See `stack_based_evaluation` in `solutions.py`.

#### Complexity

| Metric | Value |
|--------|-------|
| **Time** | O(n) -- single pass through all tokens |
| **Space** | O(n) -- stack holds at most ~n/2 operands |

#### When to Use

- Default go-to for RPN evaluation.
- Very readable; easy to explain in an interview.
- Works well when the set of operators is small and fixed.

---

### Approach 2: Stack with Lambda Dispatch

#### Intuition

Instead of an if/elif chain, we store the four operations in a dictionary mapping operator strings to lambda functions. This eliminates branching and makes the code more concise. Adding a new operator later would be a one-line dictionary entry rather than a new elif branch.

The `int()` truncation trick (`int(a / b)`) handles truncation toward zero for both positive and negative results, avoiding the need for `math.ceil` / `math.floor` logic.

#### Algorithm

1. Build a dictionary `ops` mapping `"+"`, `"-"`, `"*"`, `"/"` to their corresponding lambda functions.
2. Initialize an empty stack.
3. For each token:
   - If the token is in `ops`, pop two operands and push `ops[token](a, b)`.
   - Otherwise push `int(token)`.
4. Return the top of the stack.

#### Code

See `stack_with_lambda_dispatch` in `solutions.py`.

#### Complexity

| Metric | Value |
|--------|-------|
| **Time** | O(n) -- single pass through all tokens |
| **Space** | O(n) -- stack holds at most ~n/2 operands |

#### When to Use

- When you want concise, extensible code.
- When you might need to support additional operators in the future.
- Good for demonstrating dispatch-table design patterns in interviews.

---

## Comparison Table

| Approach | Time | Space | Pros | Cons |
|----------|------|-------|------|------|
| Stack (if/elif) | O(n) | O(n) | Explicit, easy to debug, handles truncation clearly | More verbose; adding operators means more branches |
| Stack (lambda dispatch) | O(n) | O(n) | Concise, extensible, clean separation of logic | Slightly less obvious to beginners; lambda overhead (negligible) |

---

## Key Takeaway

A **stack is the natural evaluator for postfix (RPN) expressions**. The algorithm is always the same: push operands, pop-and-apply on operators, and the final stack element is the answer. This pattern generalizes to any postfix expression evaluation, expression tree construction, and even compiler intermediate representations. Mastering this stack-based evaluation template unlocks a family of related problems.

---

## Related Problems

- **224. Basic Calculator** -- infix evaluation with parentheses (harder; uses stack for operator precedence)
- **227. Basic Calculator II** -- infix with `+`, `-`, `*`, `/` (no parentheses)
- **155. Min Stack** -- fundamental stack design
- **71. Simplify Path** -- another stack-based string processing problem
- **772. Basic Calculator III** -- infix with parentheses and all four operators
