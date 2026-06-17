# Jewels and Stones (LeetCode #771)

## Problem Statement

You're given strings `jewels` (types of stones that are jewels) and `stones` (stones you have). Each character in stones is a type of stone. Return how many of your stones are also jewels. Letters are case sensitive.

**Constraints:**
- 1 ≤ jewels.length, stones.length ≤ 50
- jewels and stones consist of English letters only
- All characters of jewels are unique

## Examples

**Example 1:**
```
Input: jewels = "aA", stones = "aAAbbbb"
Output: 3
'a' appears once, 'A' appears twice → 3 jewels.
```

## Solutions

### Approach 1 — Hash Set

**Intuition**
Put all jewel types in a set. Count stones that are in the set.

**Code**
```python
def numJewelsInStones(self, jewels, stones):
    jewel_set = set(jewels)
    return sum(s in jewel_set for s in stones)
```

**Complexity**
- Time: O(j + s). Space: O(j).

**When to use this approach**
- Best when: always — optimal and clean.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Hash Set | O(j+s) | O(j) | Only approach needed |

## Key Takeaway

Convert the lookup target to a set for O(1) membership testing. This is the most basic application of hash sets — anytime you need to check "is X in collection Y" repeatedly, build a set from Y first.

## Related Problems

- [Contains Duplicate](../contains-duplicate/) — #217
- [Ransom Note](../ransom-note/) — #383
- [Valid Anagram](../valid-anagram/) — #242
