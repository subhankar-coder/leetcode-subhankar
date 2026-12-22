"""
279. Perfect Squares
Difficulty: Medium
https://leetcode.com/problems/perfect-squares/

──────────────────────────────────────────────────

Given an integer n, return the least number of perfect square numbers
that sum to n.

A perfect square is an integer that is the square of an integer; in
other words, it is the product of some integer with itself. For
example, 1, 4, 9, and 16 are perfect squares while 3 and 11 are not.



Example 1:

Input: n = 12
Output: 3
Explanation: 12 = 4 + 4 + 4.

Example 2:

Input: n = 13
Output: 2
Explanation: 13 = 4 + 9.



Constraints:

        • 1 <= n <= 10^4
"""

import math


class Solution:
    def numSquares(self, n: int) -> int:
        # @cache
        # def dfs(rem_n):
        #     if rem_n == 0:
        #         return 0

        #     res = float("inf")
        #     for i in range(1, math.isqrt(rem_n) + 1):
        #         if i**2 <= rem_n:
        #             res = min(res, 1 + dfs(rem_n - (i**2)))

        #     return res

        # return dfs(n)
        #
        #
        # 1D Dp solution
        #
        dp = [float("inf")] * (n + 1)
        dp[0] = 0
        for i in range(1, n + 1):
            for j in range(1, math.isqrt(i) + 1):
                dp[i] = min(dp[i], ((1 + dp[i - j * j]) if j * j <= i else 0))
        # print(dp)
        return dp[-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.numSquares(n=13))
