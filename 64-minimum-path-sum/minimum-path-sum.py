from functools import cache
from itertools import accumulate


class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        R, C = len(grid), len(grid[0])

        # @cache
        # def dfs(i, j):
        #     if i >= R or j >= C:
        #         return float("inf")
        #     if i == R - 1 and j == C - 1:
        #         return grid[i][j]
        #     return grid[i][j] + min(dfs(i + 1, j), dfs(i, j + 1))

        # return dfs(0, 0)

        # 2D Dp Solution    
        # dp = [[0] * C for _ in range(R)]
        # dp[0] = list(accumulate(grid[0]))
        # for i in range(1, R):
        #     dp[i][0] += grid[i][0] + dp[i - 1][0]
        # for i in range(1, R):
        #     for j in range(1, C):
        #         dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])
        # return dp[-1][-1]

        # 1D DP solution

        dp = list(accumulate(grid[0]))
        for i in range(1, R):
            dp[0] += grid[i][0]
            for j in range(1, C):
                dp[j] = grid[i][j] + min(dp[j], dp[j - 1])
        return dp[-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.minPathSum(grid=[[1, 3, 1], [1, 5, 1], [4, 2, 1]]))
