# ============================================================
# Problem: Hand of Straights (LeetCode #846)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import Counter

# --- Approach 1: Greedy with Counter ---
# Time: O(n log n) | Space: O(n)
class GreedySolution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)
        for card in sorted(count):
            while count[card] > 0:
                for i in range(card, card + groupSize):
                    if count[i] <= 0:
                        return False
                    count[i] -= 1
        return True


# --- Approach 2: Optimized Greedy ---
# Time: O(n log n) | Space: O(n)
class OptimizedGreedySolution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)
        for card in sorted(count):
            if count[card] > 0:
                freq = count[card]
                for i in range(card, card + groupSize):
                    if count[i] < freq:
                        return False
                    count[i] -= freq
        return True


# --- LeetCode Submission ---
class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        count = Counter(hand)
        for card in sorted(count):
            if count[card] > 0:
                freq = count[card]
                for i in range(card, card + groupSize):
                    if count[i] < freq:
                        return False
                    count[i] -= freq
        return True
