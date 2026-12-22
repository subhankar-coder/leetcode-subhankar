"""
123. Best Time to Buy and Sell Stock III
Difficulty: Hard
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/

──────────────────────────────────────────────────

You are given an array prices where prices[i] is the price of a given
stock on the i^th day.

Find the maximum profit you can achieve. You may complete at most two
transactions.

Note: You may not engage in multiple transactions simultaneously
(i.e., you must sell the stock before you buy again).



Example 1:

Input: prices = [3,3,5,0,0,3,1,4]
Output: 6
Explanation: Buy on day 4 (price = 0) and sell on day 6 (price = 3),
profit = 3-0 = 3.
Then buy on day 7 (price = 1) and sell on day 8 (price = 4), profit =
4-1 = 3.

Example 2:

Input: prices = [1,2,3,4,5]
Output: 4
Explanation: Buy on day 1 (price = 1) and sell on day 5 (price = 5),
profit = 5-1 = 4.
Note that you cannot buy on day 1, buy on day 2 and sell them later,
as you are engaging multiple transactions at the same time. You must
sell before buying again.

Example 3:

Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transaction is done, i.e. max profit =
0.



Constraints:

        • 1 <= prices.length <= 10^5

        • 0 <= prices[i] <= 10^5
"""

from enum import IntEnum, auto
from functools import cache


class State(IntEnum):
    READY = auto()
    HOLD = auto()


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)

        # State Mechine Recursive
        #
        # This problem is same as 122, only instead of unlimited transactions we can do only 2
        # transactions , now as we have to keep the track of transactions as well will add it
        # in the state so now we will see index, state and k.
        #
        # a transaction is only complete when its sold so we need to decrement k when we are selling
        # if we decrement while buying then the second buy will remain unsold
        #
        # @cache
        # def dfs(idx,state,k):
        #     if idx==n:
        #         return 0 if State.READY == state else float("-inf")
        #     if k==0:
        #         return 0
        #     if state == State.HOLD:
        #         return max(dfs(idx+1,state,k),prices[idx]+dfs(idx+1,State.READY,k-1))
        #     else:
        #         return max(dfs(idx+1,state,k), -prices[idx]+dfs(idx+1,State.HOLD,k))

        # return dfs(0,State.READY,2)

        # State Machine Bottom Up
        #
        # as we can do atmost 2 transactions, so we can take 2set of rolling state (same as adding k
        # in the state)
        # hold1 and sold1 - it defines the state for the first transaction
        # hold2 and sold2 - it defiens the state for the second transaction
        #
        # see in the hold2 we are using the values of the sold1, it means on the same day with the
        # profit we are again buying the second stock or simply not buying it and carrying the hold2
        #
        # now question comes we are processing both the state for every element then how we makesure
        # that the transaction 1 is complete before transaction 2 and the answer of the sold2 is correct?
        #
        # 1. The dependency chain makes sure that its always strictly one way hold1 -> sold1 -> hold2 -> sold2
        # so hold2 is initiall -inf and can only enter from sold1, and sold2 depends on hold2, so
        # it cannot skip ahead and profit is coming into hold2 should have come from sold1
        #
        # 2. if sold1=0, then its equivalent of doing only 1 transaction, but its atmost 2 so, doing
        # 1 transaction is still acceptable.
        #
        # 3. sold2 depends on the previous hold2, hence depends on previous sold1 so we are not closing
        # both the transaction on the same day , and as hold2 depends on todays sold1, so its technically
        # keeping the 1st transaction going only +prices[i]-prices[i] =0, so it never manufactures extra profit
        #
        # 

        # hold1, sold1, hold2, sold2 = (
        #     [float("-inf")] * (n + 1),
        #     [0] * (n + 1),
        #     [float("-inf")] * (n + 1),
        #     [0] * (n + 1),
        # )

        # for i in range(n):
        #     hold1[i+1] = max(hold1[i],-prices[i])
        #     sold1[i+1] = max(sold1[i],prices[i]+hold1[i])

        #     hold2[i+1] = max(hold2[i],sold1[i+1]-prices[i])
        #     sold2[i+1] = max(sold2[i],hold2[i]+prices[i])

        # return max(sold1[-1],sold2[-1])

        # Space optimized DP
        #
        hold1, sold1, hold2, sold2 = float("-inf"), 0, float("-inf"), 0
        for i in range(n):
            sold1 = max(sold1,hold1+prices[i])
            hold1 = max(hold1,-prices[i])

            sold2 = max(sold2,hold2+prices[i])
            hold2 = max(hold2,sold1-prices[i])

        return max(sold1,sold2)

if __name__ == "__main__":
    solution = Solution()
    print(solution.maxProfit([3, 3, 5, 0, 0, 3, 1, 4]))



"""
        
 (0)             (keep)            (wait)            (keep)
                  (wait)
       ┌──┐             ┌──┐              ┌──┐              ┌──┐
                    ┌──┐
       ▼  │             ▼  │              ▼  │              ▼  │
                    ▼  │
    [start] ─buy1(-p)─► [hold1] ─sell1(+p)─► [sold1] ─buy2(-p)─►
    [hold2] ─sell2(+p)─► [sold2]    
"""
