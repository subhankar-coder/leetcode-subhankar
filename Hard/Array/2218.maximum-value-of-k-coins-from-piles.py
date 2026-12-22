"""
2218. Maximum Value of K Coins From Piles
Difficulty: Hard
https://leetcode.com/problems/maximum-value-of-k-coins-from-piles/

──────────────────────────────────────────────────

There are n piles of coins on a table. Each pile consists of a
positive number of coins of assorted denominations.

In one move, you can choose any coin on top of any pile, remove it,
and add it to your wallet.

Given a list piles, where piles[i] is a list of integers denoting the
composition of the i^th pile from top to bottom, and a positive
integer k, return the maximum total value of coins you can have in
your wallet if you choose exactly k coins optimally.



Example 1:

Input: piles = [[1,100,3],[7,8,9]], k = 2
Output: 101
Explanation:
The above diagram shows the different ways we can choose k coins.
The maximum total we can obtain is 101.

Example 2:

Input: piles =
[[100],[100],[100],[100],[100],[100],[1,1,1,1,1,1,700]], k = 7
Output: 706
Explanation:
The maximum total can be obtained if we choose all coins from the
last pile.



Constraints:

        • n == piles.length

        • 1 <= n <= 1000

        • 1 <= piles[i][j] <= 10^5

        • 1 <= k <= sum(piles[i].length) <= 2000
"""

from itertools import accumulate
from functools import cache


class Solution:
    def maxValueOfCoins(self, piles: list[list[int]], k: int) -> int:
        n, pref = len(piles), [list(accumulate(pile, initial=0)) for pile in piles]
        # print(pref)

        # @cache
        # def dfs(i, rem_k):
        #     # print(i,rem_k)
        #     if i == n or rem_k == 0:
        #         return 0
        #     res = dfs(i + 1, rem_k)
        #     for m in range(1, min(rem_k, len(piles[i])) + 1):
        #         # print(i,m)
        #         res = max(res, pref[i][m] + dfs(i + 1, rem_k - m))
        #     return res

        # return dfs(0, k)
        #
        # 2D Bottom Up DP
        #
        # dp = [[0]*(k+1) for _ in range(n+1)]
        # for i in range(1,n+1):
        #     for j in range(1,k+1):
        #         for m in range(1,min(len(piles[i-1]),j)+1):
        #             dp[i][j] = max(dp[i][j],dp[i-1][j],pref[i-1][m]+dp[i-1][j-m])
        # return dp[-1][-1]

        # 1D DP
        #
        dp = [0] * (k + 1)
        for i in range(n):
            for j in range(k, 0, -1):
                for m in range(1, min(len(piles[i - 1]), j) + 1):
                    dp[j] = max(dp[j], pref[i - 1][m] + dp[j - m])

        return dp[-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.maxValueOfCoins(piles=[[1, 100, 3], [7, 8, 9]], k=2))

"""

The problem here is we need to find out the max amount i can collect by collecting at most k coins, we can collect only the top coin
in a pile where we have n piles to choose from.

the mental model is can i pick m (1 <=m <=k) coins from an pile and remaining from other or can i choose not to pick any coins form
the current pile.

And which of these two can give me max amount.

for every possible k we have to see what is the max so we will try see every possible m and pick the best.


        x
        0 1 2 
      0 0 0 0   
    i 1 0 1 101
      2 0 7 101

      dp[i][x] = max(pref[i][x]+dp[i-1][x-m],dp[i-1][x]) for m in range(1,min(len(pile),x))


    
"""
