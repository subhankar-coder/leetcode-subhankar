from functools import cache


class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        m, n = len(matrix), len(matrix[0])
        # @cache
        # def dfs(r, c):
        #     if r >= m or c >= n or matrix[r][c] == "0":
        #         return 0
        #     return 1 + min(dfs(r + 1, c), dfs(r, c + 1), dfs(r + 1, c + 1))

        # return max(dfs(r, c) for r in range(m) for c in range(n)) ** 2

        # 2D DP Solution
        # result = 0
        # dp = [[0] * n for _ in range(m)]
        # for i in range(n):
        #     if matrix[0][i] == "1":
        #         result = dp[0][i] = 1
        # for j in range(m):
        #     if matrix[j][0] == "1":
        #         result = dp[j][0] = 1
        # for i in range(1, m):
        #     for j in range(1, n):
        #         if matrix[i][j] == "1":
        #             dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1])
        #             result = max(result, dp[i][j])
        # return result**2
        
        # 1D DP Solution
        # result=0
        # dp=matrix[0]
        


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.maximalSquare(
            matrix=[
                ["1", "0", "1", "0", "0"],
                ["1", "0", "1", "1", "1"],
                ["1", "1", "1", "1", "1"],
                ["1", "0", "0", "1", "0"],
            ]
        )
    )
