"""
121. Best Time to Buy and Sell Stock
Difficulty: Easy
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

──────────────────────────────────────────────────

You are given an array prices where prices[i] is the price of a given
stock on the i^th day.

You want to maximize your profit by choosing a single day to buy one
stock and choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If
you cannot achieve any profit, return 0.



Example 1:

Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6),
profit = 6-1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because
you must buy before you sell.

Example 2:

Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transactions are done and the max
profit = 0.



Constraints:

        • 1 <= prices.length <= 10^5

        • 0 <= prices[i] <= 10^4
"""

from enum import IntEnum, auto
from functools import cache


class State(IntEnum):
    READY = auto()
    HOLD = auto()


class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        # Top Down DP

        # look the state graph below when doing the top down we are taking into consideration
        # what state i gonna enter in the next day, so if i was in ready state i could have stayed
        # in the same ready state or could have bought stock(negetive price) and entered hold state
        #
        #
        # from hold state i have two option , either i will go next day in hold state(did not sell)
        # or have sold it (positive price) and booked the profit, as only one transaction is allowed
        # we can not go back to ready state again.

        n = len(prices)
        # State Machine DP Top Down
        # 
        # @cache
        # def dfs(idx, state):
        #     if idx == n:
        #         return 0 if state==State.READY else float("-inf")
        #     if state == State.READY:
        #         return max(-prices[idx] + dfs(idx + 1, State.HOLD), dfs(idx + 1, state))
        #     else:
        #         return max(prices[idx], dfs(idx + 1, state))

        # return dfs(0, State.READY)

                
        #State Machine Bottom Up DP
        #
        # now for the bottom up version we need to think about what state i was in the last day
        # as we are doing it from the back , here the state will change from ready, hold to
        # sold and hold
        #
        # for hold sate, either the last day i was in hold state hold[i-1] and continue holding it
        # or will buy a stock today and will be on a hold state.
        #
        # for the sold state, have two option , either i was already in a sold state yesterday and
        # continue to be on sold, or if i was on hold state yesterday i can sell (+prices[i]) and
        # book the profit, as only one transaction is allowed , no loop bwd to hold state again.
        # 
        # hold,sold = [float("-inf")]*(n+1), [0]*(n+1)

        # for i in range(n):
        #     hold[i+1]=max(hold[i],-prices[i])
        #     sold[i+1]=max(sold[i],prices[i]+hold[i])

        # return sold[-1]
        #
        #
        # As the state of the ith day depends solely on the i-1th day so instead of using array
        # to store state we can use variable of O(1) to store the prev day state before overwriting
        # it. so that we dont overwrite the previous day sate we will sort out sold state first
        # as sold as dependency of previous day hold
        #
        hold,sold = float("-inf"),0
        for i in range(n):
            sold = max(sold,hold+prices[i])
            hold = max(hold,-prices[i])
            
        return sold


if __name__ == "__main__":
    solution = Solution()
    print(solution.maxProfit([7, 1, 5, 3, 6, 4]))

"""
 
        [ready]  --> 	 [hold]   -->   [sold/done]
            buy(-price)        sell(+price)      
	        
"""
