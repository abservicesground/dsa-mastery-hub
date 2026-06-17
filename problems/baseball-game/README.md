# Baseball Game (LeetCode #682)

## Problem Statement

You are keeping score for a baseball game with peculiar rules. Given a list of strings `operations`, apply these operations in order:

- An integer x: record a new score of x
- "+": record the sum of the previous two scores
- "D": record double the previous score
- "C": invalidate and remove the previous score

Return the sum of all scores after all operations.

**Constraints:**
- 1 ≤ operations.length ≤ 1000
- operations[i] is "C", "D", "+", or a string representing an integer in range [-3×10⁴, 3×10⁴]
- "+" will always have at least two previous scores
- "C" and "D" will always have at least one previous score

## Examples

**Example 1:**
```
Input: ops = ["5","2","C","D","+"]
Output: 30
"5": record 5 → [5]
"2": record 2 → [5,2]
"C": remove 2 → [5]
"D": record 10 → [5,10]
"+": record 15 → [5,10,15]
Sum = 30
```

## Solutions

### Approach 1 — Stack

**Intuition**
Use a stack to track valid scores. Push new scores, pop for "C", and peek at the top for "D" and "+".

**Code**
```python
def calPoints(self, operations):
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
```

**Complexity**
- Time: O(n). Space: O(n).

**When to use this approach**
- Best when: always — direct simulation with a stack. This is the only meaningful approach.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Stack | O(n) | O(n) | Only approach |

## Key Takeaway

This is a straightforward stack simulation problem. The stack naturally supports the "undo" (C) operation via pop, and accessing recent elements via peek. It's a good warm-up for more complex stack problems like Evaluate Reverse Polish Notation or Daily Temperatures.

## Related Problems

- [Evaluate Reverse Polish Notation](../evaluate-reverse-polish-notation/) — #150
- [Min Stack](../min-stack/) — #155
- [Valid Parentheses](../valid-parentheses/) — #20
