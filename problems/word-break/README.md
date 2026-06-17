# Word Break

**LeetCode #139** | Medium | Dynamic Programming, BFS, Trie

## Problem Statement

Given a string `s` and a dictionary of strings `wordDict`, return `true` if `s` can be segmented into a space-separated sequence of one or more dictionary words.

**Note:** The same word in the dictionary may be reused multiple times in the segmentation.

**Constraints:**
- `1 <= s.length <= 300`
- `1 <= wordDict.length <= 1000`
- `1 <= wordDict[i].length <= 20`
- `s` and `wordDict[i]` consist of only lowercase English letters.
- All the strings of `wordDict` are **unique**.

---

## Examples

### Example 1

**Input:** `s = "leetcode"`, `wordDict = ["leet", "code"]`
**Output:** `true`

**Trace:**
- Check if any prefix of `"leetcode"` is in the dictionary.
- `"leet"` matches `wordDict` — now we need to segment `"code"`.
- `"code"` matches `wordDict` — the remaining string is empty.
- The string can be segmented as `"leet code"`.
- Answer: true.

### Example 2

**Input:** `s = "applepenapple"`, `wordDict = ["apple", "pen"]`
**Output:** `true`

**Trace:**
- DP array: `dp[0] = true` (empty prefix is always reachable).
- `dp[5] = true` because `s[0:5] = "apple"` is in the dictionary and `dp[0]` is true.
- `dp[8] = true` because `s[5:8] = "pen"` is in the dictionary and `dp[5]` is true.
- `dp[13] = true` because `s[8:13] = "apple"` is in the dictionary and `dp[8]` is true.
- The string can be segmented as `"apple pen apple"`. Note that `"apple"` is reused.
- Answer: true.

### Example 3

**Input:** `s = "catsandog"`, `wordDict = ["cats", "dog", "sand", "and", "cat"]`
**Output:** `false`

**Trace:**
- `dp[0] = true`.
- `dp[3] = true` (`"cat"` in dict, `dp[0]` true). `dp[4] = true` (`"cats"` in dict, `dp[0]` true).
- `dp[7] = true` (`"and"` in dict, `dp[4]` true). Also `dp[7]` via `"sand"` from `dp[3]`.
- Need `dp[9]` to be true. Check: `s[7:9] = "og"` not in dict, `s[4:9] = "andog"` not in dict, etc.
- No valid segmentation reaches the end of the string.
- Answer: false.

---

## Solutions

### Approach 1 — BFS (Breadth-First Search)

**Intuition**

Think of each index in the string as a node in a graph. There is a directed edge from index `i` to index `j` if `s[i:j]` is a word in the dictionary. The problem reduces to: is there a path from node 0 to node `len(s)`? BFS explores reachable indices level by level. From each reachable index `i`, we try every possible end index `j` and check if `s[i:j]` is a dictionary word. If we reach index `len(s)`, the string can be segmented.

**Algorithm**

1. Convert `wordDict` to a set for O(1) lookups.
2. Initialize a queue with index 0 and a visited set.
3. While the queue is not empty:
   - Dequeue an index `start`.
   - For each `end` from `start + 1` to `len(s)`:
     - If `s[start:end]` is in the word set and `end` not visited:
       - If `end == len(s)`, return `true`.
       - Add `end` to the queue and mark visited.
4. Return `false`.

**Code**

```python
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        from collections import deque
        word_set = set(wordDict)
        queue = deque([0])
        visited = set()
        while queue:
            start = queue.popleft()
            if start in visited:
                continue
            visited.add(start)
            for end in range(start + 1, len(s) + 1):
                if s[start:end] in word_set:
                    if end == len(s):
                        return True
                    queue.append(end)
        return False
```

**Complexity**

- **Time: O(n^2 * m)** — There are O(n) nodes, each explores up to O(n) edges, and each substring check costs O(m) where m is the average word length for hashing.
- **Space: O(n)** — The queue and visited set each store at most `n` indices.

**When to use this approach**

- **Best when:** You want to think about the problem as graph reachability, or when BFS naturally fits your mental model.
- **Avoid when:** You want the simplest implementation — DP is more concise for this problem.

---

### Approach 2 — Dynamic Programming

**Intuition**

Define `dp[i]` as true if the substring `s[0:i]` can be segmented into dictionary words. For each position `i`, we look back at every earlier position `j`: if `dp[j]` is true (meaning `s[0:j]` is segmentable) and `s[j:i]` is a dictionary word, then `s[0:i]` is also segmentable. The answer is `dp[len(s)]`.

**Algorithm**

1. Convert `wordDict` to a set for O(1) lookups.
2. Create a boolean array `dp` of size `len(s) + 1`, initialized to `false`.
3. Set `dp[0] = true` (empty string is always segmentable).
4. For each `i` from 1 to `len(s)`:
   - For each `j` from 0 to `i - 1`:
     - If `dp[j]` is true and `s[j:i]` is in the word set, set `dp[i] = true` and break.
5. Return `dp[len(s)]`.

**Code**

```python
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        word_set = set(wordDict)
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(1, n + 1):
            for j in range(i):
                if dp[j] and s[j:i] in word_set:
                    dp[i] = True
                    break
        return dp[n]
```

**Complexity**

- **Time: O(n^2 * m)** — Two nested loops over the string (O(n^2)), and each substring hash check costs O(m) where m is the substring length.
- **Space: O(n)** — The `dp` array has `n + 1` entries, plus the word set uses O(sum of word lengths).

**When to use this approach**

- **Best when:** You want the cleanest, most standard solution. This is the go-to approach for interviews.
- **Avoid when:** The dictionary contains very long words and you want to avoid redundant substring checks (use Trie + DP instead).

---

### Approach 3 — Trie + Dynamic Programming

**Intuition**

Instead of checking `s[j:i] in word_set` for every `j`, build a trie from the dictionary. At each position `i` where `dp[i]` is true, walk the trie character by character starting from `s[i]`. Whenever we reach a trie node that marks the end of a word (at position `i + k`), we set `dp[i + k] = true`. This avoids redundant substring creation and hashing — the trie naturally shares common prefixes and stops early when no dictionary word matches.

**Algorithm**

1. Build a trie from all words in `wordDict`.
2. Create a boolean array `dp` of size `len(s) + 1`, with `dp[0] = true`.
3. For each `i` from 0 to `len(s) - 1`:
   - If `dp[i]` is false, skip (this position is not reachable).
   - Start at the trie root. Walk character by character from `s[i]`:
     - If the current character is not in the trie, break.
     - Move to the child node. If this node marks a word end, set `dp[i + k + 1] = true`.
4. Return `dp[len(s)]`.

**Code**

```python
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        # Build trie from dictionary words
        trie = {}
        for word in wordDict:
            node = trie
            for char in word:
                node = node.setdefault(char, {})
            node['#'] = True  # mark end of word

        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True

        for i in range(n):
            if not dp[i]:
                continue
            # Walk the trie starting from position i
            node = trie
            for j in range(i, n):
                if s[j] not in node:
                    break
                node = node[s[j]]
                if '#' in node:
                    dp[j + 1] = True

        return dp[n]
```

**Complexity**

- **Time: O(n * L)** — For each of the `n` starting positions, we walk the trie for at most `L` steps, where `L` is the maximum word length in the dictionary (at most 20).
- **Space: O(sum of word lengths)** — The trie stores all characters from all dictionary words, plus the `dp` array uses O(n).

**When to use this approach**

- **Best when:** The dictionary is large and words share common prefixes, or when `L` (max word length) is much smaller than `n`, making trie traversal significantly faster than checking all substrings.
- **Avoid when:** The dictionary is small and simple — building a trie adds unnecessary complexity for minimal gain.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| BFS | O(n^2 * m) | O(n) | Graph-based thinking, reachability intuition |
| Dynamic Programming | O(n^2 * m) | O(n) | Clean interview solution, standard DP |
| Trie + DP | O(n * L) | O(sum of word lengths) | Large dictionaries, short max word length |

---

## Key Takeaway

String segmentation is **reachability in an implicit graph**. Each valid word ending creates an edge from one position to another, and the question is whether position 0 can reach position `n`. Whether you model this as BFS or DP, the core insight is the same: a position is reachable if some earlier reachable position can bridge to it via a dictionary word. The Trie optimization exploits the constraint that dictionary words are short (at most 20 characters), reducing the inner loop from O(n) to O(L) and making the solution practically very fast.

---

## Related Problems

- **[140. Word Break II](https://leetcode.com/problems/word-break-ii/)** — Same setup but return all possible segmentations, not just whether one exists; requires backtracking with memoization.
- **[472. Concatenated Words](https://leetcode.com/problems/concatenated-words/)** — Find all words in a list that can be formed by concatenating other words from the list; Word Break applied to each candidate.
- **[79. Word Search](https://leetcode.com/problems/word-search/)** — Search for a word in a 2D grid; different structure (grid DFS) but same theme of matching characters against a target.
- **[208. Implement Trie](https://leetcode.com/problems/implement-trie-prefix-tree/)** — Building block for the Trie + DP approach; understand tries to optimize string matching problems.
- **[2707. Extra Characters in a String](https://leetcode.com/problems/extra-characters-in-a-string/)** — Variation where you minimize leftover characters that cannot be covered by dictionary words; same DP structure with a different objective.
