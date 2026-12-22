from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        directions = [-1, 1]

        def dfs(i, j):
            for r in directions:
                if 0 <= i + r < m and grid[i + r][j] == "1":
                    grid[i + r][j] = "0"
                    dfs(i + r, j)
            for c in directions:
                if 0 <= j + c < n and grid[i][j + c] == "1":
                    grid[i][j + c] = "0"
                    dfs(i, j + c)

        islands = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    dfs(i, j)
                    islands += 1
        return islands
