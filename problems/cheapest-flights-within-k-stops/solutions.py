# ============================================================
# Problem: Cheapest Flights Within K Stops (LeetCode #787)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Bellman-Ford (K+1 iterations) ---
# Time: O(k * E) | Space: O(n)
class BellmanFordSolution:
    def findCheapestPrice(self, n: int, flights: list[list[int]],
                          src: int, dst: int, k: int) -> int:
        prices = [float('inf')] * n
        prices[src] = 0

        for _ in range(k + 1):
            # Copy to prevent cascading updates within one iteration
            temp = prices[:]
            for u, v, w in flights:
                if prices[u] + w < temp[v]:
                    temp[v] = prices[u] + w
            prices = temp

        return prices[dst] if prices[dst] != float('inf') else -1


# --- LeetCode Submission ---
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]],
                          src: int, dst: int, k: int) -> int:
        prices = [float('inf')] * n
        prices[src] = 0
        for _ in range(k + 1):
            temp = prices[:]
            for u, v, w in flights:
                if prices[u] + w < temp[v]:
                    temp[v] = prices[u] + w
            prices = temp
        return prices[dst] if prices[dst] != float('inf') else -1
