# Hand of Straights (LeetCode #846)

## Problem Statement

Alice has some number of cards given as `hand`. She wants to rearrange them into groups so that each group is of size `groupSize` and consists of consecutive cards. Return true if this is possible.

**Constraints:**
- 1 ≤ hand.length ≤ 10⁴
- 0 ≤ hand[i] ≤ 10⁹
- 1 ≤ groupSize ≤ hand.length

## Examples

**Example 1:**
```
Input: hand = [1,2,3,6,2,3,4,7,8], groupSize = 3
Output: true
Groups: [1,2,3], [2,3,4], [6,7,8]
```

**Example 2:**
```
Input: hand = [1,2,3,4,5], groupSize = 4
Output: false
```

## Solutions

### Approach 1 — Greedy with Counter

**Intuition**
Sort the cards. Always start a group from the smallest available card. For each starting card, try to form a consecutive group of groupSize. If any card in the sequence is unavailable, return false.

**Code**
```python
def isNStraightHand(self, hand, groupSize):
    if len(hand) % groupSize != 0:
        return False
    from collections import Counter
    count = Counter(hand)
    for card in sorted(count):
        while count[card] > 0:
            for i in range(card, card + groupSize):
                if count[i] <= 0:
                    return False
                count[i] -= 1
    return True
```

**Complexity**
- Time: O(n log n) for sort + O(n) for grouping. Space: O(n).

**When to use this approach**
- Best when: straightforward greedy.

---

### Approach 2 — Optimized Greedy

**Intuition**
Same greedy but process each starting card by its full count to avoid redundant inner loops.

**Code**
```python
def isNStraightHand(self, hand, groupSize):
    if len(hand) % groupSize != 0:
        return False
    from collections import Counter
    count = Counter(hand)
    for card in sorted(count):
        if count[card] > 0:
            freq = count[card]
            for i in range(card, card + groupSize):
                if count[i] < freq:
                    return False
                count[i] -= freq
    return True
```

**Complexity**
- Time: O(n log n). Space: O(n).

**When to use this approach**
- Best when: fewer iterations when many groups start at same card.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Greedy + Counter | O(n log n) | O(n) | Clear logic |
| Optimized Greedy | O(n log n) | O(n) | Better constant factor |

## Key Takeaway

Greedy "always start from the smallest" works because the smallest card MUST be the start of some group — it can't be in the middle of any group. This reasoning proves the greedy choice is optimal.

## Related Problems

- [Merge Intervals](../merge-intervals/) — #56 — Sort and greedy
- [Non-overlapping Intervals](../non-overlapping-intervals/) — #435
- [Gas Station](../gas-station/) — #134
