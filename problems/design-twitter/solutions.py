# ============================================================
# Problem: Design Twitter (LeetCode #355)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

import heapq
from collections import defaultdict

# --- Approach 1: Heap + HashMap ---
# Time: O(k log k) getNewsFeed | Space: O(n)
class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)      # userId → [(time, tweetId)]
        self.following = defaultdict(set)     # userId → set of followeeIds

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time -= 1  # Negative so min-heap acts as max-heap

    def getNewsFeed(self, userId: int) -> list[int]:
        heap = []
        self.following[userId].add(userId)  # Include own tweets

        for uid in self.following[userId]:
            if self.tweets[uid]:
                idx = len(self.tweets[uid]) - 1
                t, tid = self.tweets[uid][idx]
                heap.append((t, tid, uid, idx))

        heapq.heapify(heap)
        feed = []

        while heap and len(feed) < 10:
            t, tid, uid, idx = heapq.heappop(heap)
            feed.append(tid)
            if idx > 0:
                t2, tid2 = self.tweets[uid][idx - 1]
                heapq.heappush(heap, (t2, tid2, uid, idx - 1))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
