# Valid Parentheses

**LeetCode #20** | Easy | String, Stack

## Problem Statement

Given a string `s` containing only the characters `(`, `)`, `{`, `}`, `[`, and `]`, determine whether the input string has valid (well-formed) parentheses.

A string is valid if:
1. Every open bracket is closed by the **same type** of closing bracket.
2. Open brackets are closed in the **correct order** (i.e., no interleaving like `([)]`).
3. Every closing bracket has a corresponding open bracket of the same type.

**Constraints:**
- `1 <= s.length <= 10^4`
- `s` consists of parentheses only: `()[]{}`.

---

## Examples

### Example 1

**Input:** `s = "({[]})"`
**Output:** `True`

**Trace:**
- `(` is an opener — push onto stack. Stack: `['(']`
- `{` is an opener — push onto stack. Stack: `['(', '{']`
- `[` is an opener — push onto stack. Stack: `['(', '{', '[']`
- `]` is a closer — pop `[` from stack. `[` matches `]`. Stack: `['(', '{']`
- `}` is a closer — pop `{` from stack. `{` matches `}`. Stack: `['(']`
- `)` is a closer — pop `(` from stack. `(` matches `)`. Stack: `[]`
- End of string, stack is empty. Return `True`.

### Example 2

**Input:** `s = "([)]"`
**Output:** `False`

**Trace:**
- `(` is an opener — push onto stack. Stack: `['(']`
- `[` is an opener — push onto stack. Stack: `['(', '[']`
- `)` is a closer — pop `[` from stack. `[` does NOT match `)`. Return `False`.

### Example 3

**Input:** `s = "]"`
**Output:** `False`

**Trace:**
- `]` is a closer — stack is empty, so there is no matching opener. Return `False`.

---

## Solutions

### Approach 1 — Stack with Hash Map

**Intuition**

Bracket matching is inherently a last-in-first-out problem: the most recently opened bracket must be the first one closed. A stack models this perfectly. We push every opening bracket and, when we encounter a closing bracket, pop the top of the stack and check that the two brackets form a matching pair.

A hash map stores the closer-to-opener relationships (`")" -> "("`, etc.), giving O(1) lookups to verify matches. If the character is not a key in the map, it must be an opener.

**Algorithm**

1. Build a hash map mapping each closing bracket to its corresponding opening bracket.
2. Initialize an empty stack.
3. For each character `c` in the string:
   - If `c` is NOT in the hash map (it is an opener), push it onto the stack.
   - If `c` IS in the hash map (it is a closer):
     - If the stack is empty, return `False` (no opener to match).
     - Pop the top of the stack. If the popped character does not equal `hashmap[c]`, return `False` (mismatched pair).
4. After processing all characters, return `True` only if the stack is empty (all openers were matched).

**Code**

```python
class Solution:
    def isValid(self, s: str) -> bool:
        hashmap = {")": "(", "}": "{", "]": "["}
        stk = []
        for c in s:
            if c not in hashmap:
                stk.append(c)
            else:
                if not stk:
                    return False
                else:
                    popped = stk.pop()
                    if popped != hashmap[c]:
                        return False
        return not stk
```

**Complexity**

- **Time: O(n)** — Each character is visited exactly once. Hash map lookups, stack pushes, and stack pops are all O(1), so the total work is proportional to the length of the string.
- **Space: O(n)** — In the worst case (e.g., `"(((((("`) every character is pushed onto the stack.

**When to use this approach**

- **Best when:** You want clean, extensible code. Adding new bracket types (e.g., `<>`) only requires adding one entry to the hash map.
- **Avoid when:** There is no real reason to avoid this approach. It is the standard interview solution.

---

### Approach 2 — Stack with Direct Matching

**Intuition**

The same stack logic applies, but instead of a hash map, we use explicit `if`/`elif` conditions to check whether the popped opener matches the current closer. This avoids building a hash map entirely and can be slightly more readable when the set of bracket types is small and fixed.

**Algorithm**

1. Initialize an empty stack.
2. For each character `c` in the string:
   - If `c` is an opening bracket (`(`, `[`, or `{`), push it onto the stack.
   - Otherwise `c` is a closing bracket:
     - If the stack is empty, return `False`.
     - Pop the top of the stack.
     - Check whether the popped opener and `c` form a valid pair using direct comparisons. If not, return `False`.
3. After processing all characters, return `True` only if the stack is empty.

**Code**

```python
class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        for c in s:
            if c in "({[":
                stk.append(c)
            else:
                if not stk:
                    return False
                popped = stk.pop()
                if (c == ")" and popped != "(") or \
                   (c == "]" and popped != "[") or \
                   (c == "}" and popped != "{"):
                    return False
        return not stk
```

**Complexity**

- **Time: O(n)** — Same single-pass traversal as Approach 1. The constant-time matching comparisons replace the hash map lookup but do not change the asymptotic cost.
- **Space: O(n)** — The stack can still grow to hold all n characters in the worst case. The only difference from Approach 1 is the absence of the hash map, which is O(1) space for three fixed entries — a negligible saving.

**When to use this approach**

- **Best when:** The bracket set is small and fixed (just three types), and you want to avoid even a tiny hash map for simplicity or minimal overhead.
- **Avoid when:** The bracket set might expand. Adding a new type requires modifying conditional logic in multiple places rather than adding a single map entry.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Stack with Hash Map | O(n) | O(n) | General case, extensible to new bracket types |
| Stack with Direct Matching | O(n) | O(n) | Fixed bracket set, minimal data structures |

---

## Key Takeaway

Valid Parentheses is the textbook introduction to the **stack data structure**. The core insight is that bracket matching follows a last-in-first-out pattern: the most recently opened bracket must close first. Any time a problem involves nested or hierarchical pairing — HTML tags, function calls, directory paths — a stack is the natural tool. The hash map variant also demonstrates a useful pattern: encoding relationships in a lookup table rather than branching logic, which makes code easier to extend and less error-prone.

---

## Related Problems

- **[22. Generate Parentheses](https://leetcode.com/problems/generate-parentheses/)** — Generates all valid combinations of n pairs of parentheses using backtracking.
- **[32. Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/)** — Finds the length of the longest well-formed parentheses substring using a stack or dynamic programming.
- **[71. Simplify Path](https://leetcode.com/problems/simplify-path/)** — Uses a stack to process directory components (`.`, `..`) in a Unix-style path.
- **[150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/)** — Another classic stack problem where operators consume the top two stack elements.
- **[921. Minimum Add to Make Parentheses Valid](https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/)** — Counts the minimum insertions needed to balance a parentheses string.
