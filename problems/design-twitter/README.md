# Design Twitter (LeetCode #355)

## Problem Statement

Design a simplified Twitter with: postTweet, getNewsFeed (10 most recent tweets from user and followees), follow, and unfollow.

**Constraints:**
- 1 ≤ userId, followerId, followeeId ≤ 500
- 0 ≤ tweetId ≤ 10⁴
- At most 3 × 10⁴ calls

## Solutions

### Approach 1 — Heap + HashMap

**Intuition**
Each user has a list of tweets (with timestamps). For getNewsFeed, use a max-heap to merge the most recent tweets from the user and all followees (similar to merge K sorted lists).

**Code**
```python
import heapq
from collections import defaultdict

class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId, tweetId):
        self.tweets[userId].append((self.time, tweetId))
        self.time -= 1  # Negative for max-heap behavior

    def getNewsFeed(self, userId):
        heap = []
        self.following[userId].add(userId)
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

    def follow(self, followerId, followeeId):
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId, followeeId):
        self.following[followerId].discard(followeeId)
```

**Complexity**
- Time: O(k log k) for getNewsFeed where k = number of followees. Space: O(n).

## Key Takeaway

Design Twitter combines merge K sorted lists with a social graph. The heap merges the latest tweets from all followees efficiently. Using negative timestamps turns Python's min-heap into a max-heap.

## Related Problems

- [Merge K Sorted Lists](../merge-k-sorted-lists/) — #23
- [LRU Cache](../lru-cache/) — #146
- [Top K Frequent Elements](../top-k-frequent-elements/) — #347
