# Letter Combinations of a Phone Number (LeetCode #17)

## Problem Statement

Given a string containing digits from 2-9, return all possible letter combinations that the number could represent (like on a phone keypad). Return the answer in any order.

Mapping: 2→abc, 3→def, 4→ghi, 5→jkl, 6→mno, 7→pqrs, 8→tuv, 9→wxyz.

**Constraints:**
- 0 ≤ digits.length ≤ 4
- digits[i] is a digit in the range ['2', '9']

## Examples

**Example 1:**
```
Input: digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]

2 → {a,b,c}, 3 → {d,e,f}
All combinations of one letter from each group.
```

**Example 2:**
```
Input: digits = ""
Output: []
```

## Solutions

### Approach 1 — Backtracking

**Intuition**
Classic backtracking: for each digit, try each letter it maps to, recurse on the remaining digits, then undo the choice. The recursion tree has branching factor 3-4 (letters per digit) and depth n (number of digits).

**Algorithm**
1. Map each digit to its letters.
2. Backtrack: at each position, try each letter, recurse, then undo.
3. When index reaches end of digits, add current combination to results.

**Code**
```python
def letterCombinations(self, digits):
    if not digits: return []
    phone = {'2':'abc','3':'def','4':'ghi','5':'jkl',
             '6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}
    result = []
    def backtrack(i, cur):
        if i == len(digits):
            result.append(''.join(cur))
            return
        for c in phone[digits[i]]:
            cur.append(c)
            backtrack(i + 1, cur)
            cur.pop()
    backtrack(0, [])
    return result
```

**Complexity**
- Time: O(4^n · n) — up to 4 choices per digit, n digits, O(n) to build each string.
- Space: O(n) — recursion depth (output not counted).

**When to use this approach**
- Best when: interview standard. Clear backtracking template.
- Avoid when: you prefer iterative style.

---

### Approach 2 — Iterative (BFS-style)

**Intuition**
Start with an empty string. For each digit, expand every existing combination by appending each possible letter. This builds combinations level by level like BFS.

**Algorithm**
1. Start with combinations = [''].
2. For each digit, create new list by appending each letter to each existing combo.
3. Return final combinations.

**Code**
```python
def letterCombinations(self, digits):
    if not digits: return []
    phone = {'2':'abc','3':'def','4':'ghi','5':'jkl',
             '6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}
    combos = ['']
    for digit in digits:
        combos = [c + letter for c in combos for letter in phone[digit]]
    return combos
```

**Complexity**
- Time: O(4^n · n).
- Space: O(4^n) — stores all combinations at each level.

**When to use this approach**
- Best when: you want a concise, iterative solution.
- Avoid when: memory is tight and n is large (stores all intermediate combinations).

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Backtracking | O(4^n · n) | O(n) | Interview standard, clear template |
| Iterative | O(4^n · n) | O(4^n) | Concise, Pythonic |

## Key Takeaway

This is the simplest backtracking problem — each position has independent choices with no constraints between them. It's a great introduction to the backtracking template (choose → explore → unchoose) before tackling constrained problems like N-Queens or Sudoku.

## Related Problems

- [Combination Sum](../combination-sum/) — #39 — Backtracking with sum constraint
- [Permutations](../permutations/) — #46 — All permutations
- [Generate Parentheses](../generate-parentheses/) — #22 — Constrained generation
- [Combinations](https://leetcode.com/problems/combinations/) — #77
- [Subsets](https://leetcode.com/problems/subsets/) — #78
