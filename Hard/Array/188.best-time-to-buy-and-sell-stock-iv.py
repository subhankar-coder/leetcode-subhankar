"""
188. Best Time to Buy and Sell Stock IV
Difficulty: Hard
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/

──────────────────────────────────────────────────

You are given an integer array prices where prices[i] is the price of
a given stock on the i^th day, and an integer k.

Find the maximum profit you can achieve. You may complete at most k
transactions: i.e. you may buy at most k times and sell at most k
times.

Note: You may not engage in multiple transactions simultaneously
(i.e., you must sell the stock before you buy again).



Example 1:

Input: k = 2, prices = [2,4,1]
Output: 2
Explanation: Buy on day 1 (price = 2) and sell on day 2 (price = 4),
profit = 4-2 = 2.

Example 2:

Input: k = 2, prices = [3,2,6,5,0,3]
Output: 7
Explanation: Buy on day 2 (price = 2) and sell on day 3 (price = 6),
profit = 6-2 = 4. Then buy on day 5 (price = 0) and sell on day 6
(price = 3), profit = 3-0 = 3.



Constraints:

        • 1 <= k <= 100

        • 1 <= prices.length <= 1000

        • 0 <= prices[i] <= 1000
"""

from enum import IntEnum, auto
from functools import cache


class State(IntEnum):
    READY = auto()
    HOLD = auto()


class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)
        # State Machine DP Recursion
        # 
        # This problem is quite same as the 123 problem , here its more generalized version
        # where we are asked to get the max profit where we can do atmost k transactions
        # so instead of sending hardcoded state value we are sending k in the state else its
        # same as the problem 188.
        # 
        # @cache
        # def dfs(idx, state, k):
        #     if idx == n:
        #         return 0 if state == State.READY else float("-inf")
        #     if k==0:
        #         return 0
        #     if state == State.HOLD:
        #         return max(
        #             dfs(idx + 1, state, k),
        #             prices[idx] + dfs(idx + 1, State.READY, k - 1),
        #         )
        #     else:
        #         return max(
        #             dfs(idx + 1, state, k), -prices[idx] + dfs(idx + 1, State.HOLD, k)
        #         )

        # return dfs(0, State.READY, k)

        # State Machine DP Bottom Up
        #
        # In this problem we need to have k number of running states instead of 2 that we
        # have seen in the problem 188.
        #
        # One simple way to achieve this is to run a loop for 1..k+1 and do the same processing
        #
        # things to rmbr , the array states is the transaction states not the state machine states
        # like [start], so it can not be initialized by the -price,0
        #
        # every inner row of the states tells about the hold and sold state of the mth transaction
        #
        # 
        states = [[float("-inf"),0]for _ in range(k+1)]
        for i in range(n):
            for m in range(1,k+1):
                states[m][1] = max(states[m][1],prices[i]+states[m][0])
                states[m][0] = max(states[m][0], -prices[i]+states[m-1][1])
        return max(inner[1] for inner in states)
        
if __name__ == "__main__":
    solution = Solution()
    print(solution.maxProfit(k = 2, prices = [2,4,1]))
