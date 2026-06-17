# 22. Generate Parentheses

## Problem Statement

Given an integer `n`, generate all combinations of well-formed (valid) parentheses using exactly `n` pairs of parentheses. A combination is well-formed if every opening parenthesis `(` has a corresponding closing parenthesis `)` and they are properly nested.

**Constraints:**
- `1 <= n <= 8`

---

## Examples

### Example 1: n = 3

**Input:** `n = 3`
**Output:** `["((()))", "(()())", "(())()", "()(())", "()()()"]`

**Recursion tree trace (backtracking approach):**

```
                          backtrack(open=0, close=0, "")
                                      |
                          backtrack(1, 0, "(")
                         /                        \
              backtrack(2, 0, "((")            backtrack(1, 1, "()")
              /              \                        |
    backtrack(3, 0, "(((")  backtrack(2, 1, "(()")  backtrack(2, 1, "()(")
         |                  /            \           /            \
  backtrack(3, 1, "((()") bkt(3,1,"(()(" bkt(2,2,"(())") bkt(3,1,"()((") bkt(2,2,"()()")
         |                  |              |                |              |
  backtrack(3, 2, "((()")  ...           backtrack(2,2      ...          RESULT
         |                               adds ")" -> "(())()"           "()()"
  backtrack(3, 3, "((())") 
         |
      RESULT "((()))"
```

Each node decides: can I add `(`? (if open < n) Can I add `)`? (if close < open). Leaves at length 2n are valid results.

### Example 2: n = 1

**Input:** `n = 1`
**Output:** `["()"]`

Only one pair means only one valid combination.

### Example 3: n = 2

**Input:** `n = 2`
**Output:** `["(())", "()()"]`

**Trace:**
```
backtrack(0, 0, "")
  -> backtrack(1, 0, "(")
       -> backtrack(2, 0, "((")
            -> backtrack(2, 1, "(()")
                 -> backtrack(2, 2, "(())") => RESULT
       -> backtrack(1, 1, "()")
            -> backtrack(2, 1, "()(")
                 -> backtrack(2, 2, "()()") => RESULT
```

---

## Solutions

### Approach 1: Backtracking with Open/Close Counts

#### Intuition

The key insight is that at any point while building a parentheses string, we have two constrained choices:
1. **Add `(`** -- only if we have not yet used all `n` opening parentheses (i.e., `open_count < n`).
2. **Add `)`** -- only if there is an unmatched opening parenthesis to close (i.e., `close_count < open_count`).

By tracking these two counts, we prune invalid branches early. Every path that reaches length `2n` is guaranteed to be valid -- no post-hoc validation needed.

#### Algorithm

1. Start with an empty string and both counters at 0.
2. At each step, try adding `(` if `open_count < n`.
3. Try adding `)` if `close_count < open_count`.
4. When the string reaches length `2n`, add it to results.
5. Backtrack by removing the last character after each recursive call.

#### Code

```python
def generateParenthesis(self, n: int) -> List[str]:
    result, current = [], []

    def backtrack(open_count, close_count):
        if len(current) == 2 * n:          # base case: full-length string
            result.append("".join(current))
            return
        if open_count < n:                  # can still add '('
            current.append("(")
            backtrack(open_count + 1, close_count)
            current.pop()                   # undo choice
        if close_count < open_count:        # can close an open paren
            current.append(")")
            backtrack(open_count, close_count + 1)
            current.pop()                   # undo choice

    backtrack(0, 0)
    return result
```

#### Complexity

| Metric | Value |
|--------|-------|
| **Time** | O(4^n / sqrt(n)) -- the n-th Catalan number bounds the valid sequences |
| **Space** | O(n) -- recursion depth is 2n, and the current path uses O(n) space |

#### When to Use

- Default choice for this problem -- simple, efficient, and easy to explain in interviews.
- Whenever the search space can be pruned by constraint propagation (open/close counts).
- When you need all solutions, not just a count.

---

### Approach 2: BFS / Iterative Generation

#### Intuition

Instead of recursion, we can build valid strings level by level using a queue (BFS). Each "state" in the queue is a partial string along with its open and close counts. We expand each state by appending `(` or `)` where valid, and collect complete strings when they reach length `2n`.

This avoids recursion overhead and makes the generation process explicit.

#### Algorithm

1. Initialize a queue with the starting state: `("", 0, 0)`.
2. While the queue is not empty, dequeue a state `(s, open, close)`.
3. If `len(s) == 2 * n`, add `s` to results.
4. Otherwise, enqueue `(s + "(", open + 1, close)` if `open < n`.
5. Enqueue `(s + ")", open, close + 1)` if `close < open`.

#### Code

```python
from collections import deque

def generateParenthesis(self, n: int) -> List[str]:
    result = []
    # Each queue entry: (current_string, open_count, close_count)
    queue = deque([("", 0, 0)])

    while queue:
        current_str, open_count, close_count = queue.popleft()

        if len(current_str) == 2 * n:      # complete valid combination
            result.append(current_str)
            continue

        if open_count < n:                  # can still add '('
            queue.append((current_str + "(", open_count + 1, close_count))
        if close_count < open_count:        # can close an open paren
            queue.append((current_str + ")", open_count, close_count + 1))

    return result
```

#### Complexity

| Metric | Value |
|--------|-------|
| **Time** | O(4^n / sqrt(n)) -- same number of valid sequences generated |
| **Space** | O(4^n / sqrt(n)) -- the queue holds all partial states at the widest BFS level |

#### When to Use

- When you want to avoid recursion (e.g., stack depth concerns, though n <= 8 makes this unlikely here).
- When an iterative solution is preferred for clarity or debugging.
- Useful as a pattern when BFS-style enumeration is more natural for the problem.

---

## Comparison Table

| Aspect | Backtracking (DFS) | BFS / Iterative |
|---|---|---|
| **Strategy** | Depth-first with pruning | Breadth-first expansion |
| **Time** | O(4^n / sqrt(n)) | O(4^n / sqrt(n)) |
| **Space** | O(n) recursion stack | O(4^n / sqrt(n)) queue |
| **Implementation** | Recursive, concise | Iterative, explicit state |
| **Memory efficiency** | Better -- only one path in memory | Worse -- stores all partial states |
| **Interview preference** | Preferred -- demonstrates backtracking mastery | Good alternative if asked for iterative |
| **Debugging** | Harder to trace | Easier to inspect queue state |

---

## Key Takeaway

**Constrained generation via backtracking** is the central pattern here. Rather than generating all 2^(2n) binary strings of `(` and `)` and filtering for validity, backtracking enforces constraints (open < n, close < open) at every step, so only valid prefixes are ever explored. This "generate only valid candidates" approach is far more efficient than "generate all, then filter" and applies broadly to combinatorial problems like permutations, subsets, N-Queens, and Sudoku.

---

## Related Problems

| Problem | Relationship |
|---|---|
| **17. Letter Combinations of a Phone Number** | Same backtracking pattern with constrained choices |
| **39. Combination Sum** | Backtracking with a running total constraint |
| **46. Permutations** | Backtracking over all orderings |
| **51. N-Queens** | Constrained placement via backtracking |
| **78. Subsets** | Backtracking to enumerate all subsets |
| **241. Different Ways to Add Parentheses** | Parentheses + divide-and-conquer |
| **301. Remove Invalid Parentheses** | Inverse problem -- remove to make valid |
