# Maximum Number of Balloons (LeetCode #1189)

## Problem Statement

Given a string `text`, return the maximum number of instances of the word "balloon" that can be formed using characters from text. Each character can only be used once.

**Constraints:**
- 1 ≤ text.length ≤ 10⁴
- text consists of lower case English letters only

## Examples

**Example 1:**
```
Input: text = "nlaebolko"
Output: 1
```

**Example 2:**
```
Input: text = "loonbalxballpoon"
Output: 2
```

## Solutions

### Approach 1 — Character Counting

**Intuition**
Count the frequency of each character in text. "balloon" needs: b×1, a×1, l×2, o×2, n×1. The answer is the minimum of (count[b]/1, count[a]/1, count[l]/2, count[o]/2, count[n]/1).

**Code**
```python
def maxNumberOfBalloons(self, text):
    from collections import Counter
    count = Counter(text)
    return min(count['b'], count['a'], count['l'] // 2, count['o'] // 2, count['n'])
```

**Complexity**
- Time: O(n). Space: O(1) — at most 26 keys.

**When to use this approach**
- Best when: always — direct frequency counting.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Counting | O(n) | O(1) | Only approach needed |

## Key Takeaway

"How many times can you form word X from characters Y" reduces to: count frequencies in Y, divide each by the required count in X, take the minimum. The bottleneck character (the one that runs out first) determines the answer.

## Related Problems

- [Ransom Note](../ransom-note/) — #383 — Can you form it at all?
- [Valid Anagram](../valid-anagram/) — #242
- [Group Anagrams](../group-anagrams/) — #49
