"""
1049. Last Stone Weight II
Difficulty: Medium
https://leetcode.com/problems/last-stone-weight-ii/

──────────────────────────────────────────────────

You are given an array of integers stones where stones[i] is the
weight of the i^th stone.

We are playing a game with the stones. On each turn, we choose any
two stones and smash them together. Suppose the stones have weights x
and y with x <= y. The result of this smash is:

        • If x == y, both stones are destroyed, and

• If x != y, the stone of weight x is destroyed, and the stone of
weight y has new weight y - x.

At the end of the game, there is at most one stone left.

Return the smallest possible weight of the left stone. If there are
no stones left, return 0.



Example 1:

Input: stones = [2,7,4,1,8,1]
Output: 1
Explanation:
We can combine 2 and 4 to get 2, so the array converts to [2,7,1,8,1]
then,
we can combine 7 and 8 to get 1, so the array converts to [2,1,1,1]
then,
we can combine 2 and 1 to get 1, so the array converts to [1,1,1]
then,
we can combine 1 and 1 to get 0, so the array converts to [1], then
that's the optimal value.

Example 2:

Input: stones = [31,26,33,21,40]
Output: 5



Constraints:

        • 1 <= stones.length <= 30

        • 1 <= stones[i] <= 100
"""

from functools import cache


class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        n, sm = len(stones), sum(stones)
        mid = sm // 2
        # @cache
        # def dfs(i, curr_sum):
        #     if i == n:
        #         return abs(sm - 2 * curr_sum)
        #     return min(
        #         abs(sm - 2 * curr_sum),
        #         dfs(i + 1, curr_sum + stones[i]),
        #         dfs(i + 1, curr_sum),
        #     )

        # return dfs(0, 0)
        # print(mid,sm)
        # dp = [[0] * (mid + 1) for _ in range(n + 1)]
        # for i in range(1, n + 1):
        #     for j in range(mid + 1):
        #         skip, take = (
        #             dp[i - 1][j],
        #             stones[i - 1]
        #             + (dp[i - 1][j - stones[i - 1]] if j >= stones[i - 1] else 0),
        #         )
        #         dp[i][j] = max(skip, take if take <= j else 0, dp[i][j - 1])
        # return sm - 2 * dp[-1][-1]

        dp = [0] * (mid + 1)
        for i in range(1, n + 1):
            for j in range(mid,stones[i-1]-1,-1):
                skip, take = dp[j], stones[i - 1] + dp[j - stones[i - 1]]
                dp[j] = max(skip, take)

        # print(2*dp[-1],sm)
        return sm - 2 * dp[-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.lastStoneWeightII([31, 26, 33, 21, 40]))
"""

    2,7,4,1,8,1, total = 23
            dfs(0,0)
            curr=0,left=23
           /              \
        dfs(1,2)          dfs(1,0)
       curr=2             curr=0
       left=21            left=23

    we have to minimize the difference between two halves, so have to minimize - |sm-2*curr_sum|
    hence, |sm-2*curr_sum| ~= 0, |sm//2-curr_sum| ~=0

    so we need to minimize diff between total//2 and curr_sum

    mid=23//2 = 11

    in bottom up based approach we have to find the nearest element to the

    Notice that the current state is only dependent on the previous state, so we can use 1d dp to solve this.
    but we have to find j-w in the previous array, now if we move left to write we will overwrite it.

    so instead will move from right to left, mid to w-1 , so that the subset sums greater than w can use the previous states values.     
    
"""
