"""
122. Best Time to Buy and Sell Stock II
Difficulty: Medium
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/

──────────────────────────────────────────────────

You are given an integer array prices where prices[i] is the price of
a given stock on the i^th day.

On each day, you may decide to buy and/or sell the stock. You can
only hold at most one share of the stock at any time. However, you can
sell and buy the stock multiple times on the same day, ensuring you
never hold more than one share of the stock.

Find and return the maximum profit you can achieve.



Example 1:

Input: prices = [7,1,5,3,6,4]
Output: 7
Explanation: Buy on day 2 (price = 1) and sell on day 3 (price = 5),
profit = 5-1 = 4.
Then buy on day 4 (price = 3) and sell on day 5 (price = 6), profit =
6-3 = 3.
Total profit is 4 + 3 = 7.

Example 2:

Input: prices = [1,2,3,4,5]
Output: 4
Explanation: Buy on day 1 (price = 1) and sell on day 5 (price = 5),
profit = 5-1 = 4.
Total profit is 4.

Example 3:

Input: prices = [7,6,4,3,1]
Output: 0
Explanation: There is no way to make a positive profit, so we never
buy the stock to achieve the maximum profit of 0.



Constraints:

        • 1 <= prices.length <= 3 * 10^4

        • 0 <= prices[i] <= 10^4
"""

from enum import IntEnum, auto
from functools import cache


class State(IntEnum):
    READY = auto()
    HOLD = auto()


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # State Machine Dp Recursion
        #
        # The only difference between this and question no 121 is in this version we can do
        # multiple transactions, so instead of ending the transaction after selling , we go back
        # to the ready state again. 
        n = len(prices)

        # @cache
        # def dfs(idx, state):
        #     if idx == n:
        #         return 0
        #     if state == State.READY:
        #         return max(dfs(idx + 1, state), -prices[idx] + dfs(idx + 1, State.HOLD))
        #     else:
        #         return max(dfs(idx + 1, state), prices[idx] + dfs(idx + 1, State.READY))

        # return dfs(0, State.READY)

        # State Machine Dp Bottom Up
        # 
        # In the bottom up version, we are again looking the state graph form the incoming
        # edges from yesterday.
        # on a day if i am on sold state,then there are two possibilities, either i was in
        # sold state and i continued to be so or yesterday i was in hold state i booked the
        # profit today and has come to sold state
        #
        # If today i am in hold state either i was in hold state in yesterday and continued
        # to be in the hold state or i was in ready state(either starting fresh or after selling
        # came into ready state and from there have bought one stock today), so we have to take
        # into consideration of sold[i]

        # hold,sold = [float("-inf")]*(n+1),[0]*(n+1)
        # for i in range(n):
        #     sold[i+1] = max(sold[i],prices[i]+hold[i])
        #     hold[i+1] = max(hold[i],-prices[i]+sold[i])
        # return sold[-1]
        #
        #
        # State Machine Dp Bottom Up Space optimized
        #
        #
        # We can again see that the current step state is solely dependent on the previous step
        # states, so instead of maitaining the array we can have a variable to maintain the previous
        # step state, but see here both the sold and hold depends on each others previous step,
        # so we have to create a temp variable to maintain either ones previous step state.
        #
        #
        hold,sold = float("-inf"),0
        for i in range(n):
            prev_hold = hold
            hold = max(hold,-prices[i]+sold)
            sold = max(sold,prices[i]+prev_hold)
        return sold

if __name__ == "__main__":
    solution = Solution()
    print(solution.maxProfit(prices=[7, 1, 5, 3, 6, 4]))


"""
    (wait: +0)                     (keep: +0)
     ┌─────┐                        ┌─────┐
     ▼     │                        ▼     │
[ sold / ready ] ──buy (-price)──► [ hold ]
     ▲                                │
     │                                │
     └──────────sell (+price)─────────┘
"""
