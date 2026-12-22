"""
322. Coin Change
Difficulty: Medium
https://leetcode.com/problems/coin-change/

──────────────────────────────────────────────────

You are given an integer array coins representing coins of different
denominations and an integer amount representing a total amount of
money.

Return the fewest number of coins that you need to make up that
amount. If that amount of money cannot be made up by any combination
of the coins, return -1.

You may assume that you have an infinite number of each kind of coin.



Example 1:

Input: coins = [1,2,5], amount = 11
Output: 3
Explanation: 11 = 5 + 5 + 1

Example 2:

Input: coins = [2], amount = 3
Output: -1

Example 3:

Input: coins = [1], amount = 0
Output: 0



Constraints:

        • 1 <= coins.length <= 12

        • 1 <= coins[i] <= 2^31 - 1

        • 0 <= amount <= 10^4
"""

from functools import cache


class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        n = len(coins)
        # @cache
        # def dfs(rem_amt):
        #     if rem_amt == 0:
        #         return 0
        #     res = float("inf")
        #     for j in range( n):
        #         if rem_amt >= coins[j]:
        #             res = min(res, 1 + dfs(rem_amt - coins[j]))

        #     return res

        # result =  dfs(amount)
        # return result if result < float("inf") else -1
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        for coin in coins:
            for amt in range(coin, amount + 1):
                dp[amt] = min(dp[amt], 1 + dp[amt - coin])

        return dp[-1] if dp[-1] != float("inf") else -1


if __name__ == "__main__":
    solution = Solution()
    print(solution.coinChange(coins=[2], amount=3))


"""

    0 1 2 3 4 5 6 7 8 9 10 11
    0 1 1 2 2 1 2 2 3 3 2  3
"""
