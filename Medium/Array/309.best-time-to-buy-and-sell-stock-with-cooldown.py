"""
309. Best Time to Buy and Sell Stock with Cooldown
Difficulty: Medium
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/

──────────────────────────────────────────────────

You are given an array prices where prices[i] is the price of a given
stock on the i^th day.

Find the maximum profit you can achieve. You may complete as many
transactions as you like (i.e., buy one and sell one share of the
stock multiple times) with the following restrictions:

• After you sell your stock, you cannot buy stock on the next day
(i.e., cooldown one day).

Note: You may not engage in multiple transactions simultaneously
(i.e., you must sell the stock before you buy again).



Example 1:

Input: prices = [1,2,3,0,2]
Output: 3
Explanation: transactions = [buy, sell, cooldown, buy, sell]

Example 2:

Input: prices = [1]
Output: 0



Constraints:

        • 1 <= prices.length <= 5000

        • 0 <= prices[i] <= 1000
"""

from enum import IntEnum, auto
from functools import cache


class State(IntEnum):
    HOLD = auto()
    SOLD = auto()
    REST = auto()


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        # State Machine Recursion
        #
        # The problem statement is pretty much same as the 122, the change here is after selling
        # we have to wait for 1 more day before buying, so instead of 2 states here we have 3
        #
        # HOLD - i am holding a share from yesterday or i have bough one today and holding it
        # SOLD - i have sold a stock today ( like 121 i can not buy one so its only the profit)
        # REST - i am in cooldown phase after selling it yesterday or i was already in rest from
        # yesterday
        #
        # now how the state transfers,
        #
        # if i am in REST state today i can choose to either stay on rest or buy a stock today(-price)
        # and then come on to HOLD state.
        #
        # if i am in HOLD state today i can choose to either stay on hold state or can sell a stock
        #  (+price) and go onto SOLD state.
        #
        # if i am on SOLD state today i have only one option i have to got to the REST state tomorrow.
        #
        # and the answer is the max while performing this state transitions.
        #

        # @cache
        # def dfs(idx, state):
        #     if idx == n:
        #         return 0
        #     if state == State.REST:
        #         return max(dfs(idx + 1, state), -prices[idx] + dfs(idx + 1, State.HOLD))
        #     elif state == State.HOLD:
        #         return max(dfs(idx + 1, state), prices[idx] + dfs(idx + 1, State.SOLD))
        #     else:
        #         return dfs(idx + 1, State.REST)

        # return dfs(0, State.REST)
        #
        #
        # State Machine DP Bottom UP
        #
        # for the bottom up version , instead of reading what we can choose tomorrow, we see
        # what was my choice yesterday and what are the possibility today
        #
        # for rest state, either it was in rest yesterday or it was in sold state yesterday(cooldown)
        #
        # for hold state, either it was in rest yesterday or i have bought today from yesterdays
        # rest state(-price)
        #
        # for sold state the only possibility is we have booked the profit today(+price) form yesterdays
        # hold state(same as 121 problem), as we can not do much, its not needed to carry yesterdays
        # sold state cause that already gets covered in the rest (as rest is taking form sold[i])
        # and hold only takes rest state into consideration.
        #
        # also we are returning max(rest,sold), so tells the max result of either i sell on the last day
        #
        # or i was holding some max profit from a previous sell and after the cooldown i never bought anythng

        # rest,hold,sold = [0]*(n+1),[float("-inf")]*(n+1), [0]*(n+1)
        # for i in range(n):
        #     rest[i+1] = max(rest[i],sold[i])
        #     hold[i+1] = max(hold[i],rest[i]-prices[i])
        #     sold[i+1] = hold[i]+prices[i]

        # return max(sold[-1],rest[-1])

        # Since all the three states for today depends only on the yesterdays value
        # instead of creating three arrays we can use three variables to store the previous step
        # and can update those vairables for every day.
        #
        #
        hold,sold,rest = float("-inf"),float("-inf"),0

        for i in range(n):
            hold,sold,rest = (
                max(hold,rest-prices[i]),
                hold+prices[i],
                max(rest,sold)
            )

        return max(sold,rest)

if __name__ == "__main__":
    solution = Solution()
    print(solution.maxProfit(prices=[1, 2, 3, 0, 2]))
"""

          (rest: 0)                  (keep: 0)
           ┌───┐                       ┌───┐
           ▼   │                       ▼   │
        [rest] ───buy(-prices[i])──► [hold]
           ▲                           │
           │                           │ sell(+prices[i])
           │                           ▼
           └───after 1 day (+0)───── [sold]

"""
