from functools import cache


class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        directions = [-1, 0, 1]

        @cache
        def dfs(i, j1, j2):
            if i >= m:
                return 0
            if (j1 >= n or j1 < 0) and j2 < n:
                return grid[i][j2]
            if (j2 >= n or j2 < 0) and j1 < n:
                return grid[i][j1]
            if j1 >= n and j2 >= n:
                return 0
            # print(i, j1, j2)
            collected_cherry = grid[i][j1] + (grid[i][j2] if j1 != j2 else 0)
            max_collected = float("-inf")
            for k1 in directions:
                for k2 in directions:
                    max_collected = max(max_collected, dfs(i + 1, j1 + k1, j2 + k2))

            return collected_cherry + max_collected

        return dfs(0, 0, n - 1)


if __name__ == "__main__":
    solution = Solution()
    print(solution.cherryPickup([[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]]))
"""
      3 1 1
      2 5 1
      1 5 5
      2 1 1

      observation: from a row a robot will pick only one cell
      so if my states are (i,j1,j2)

      so for every row we will check the possible position of the two robots
      if they are in two different cell will will take grid[i][c1]+grid[i][c2]
      else if c1==c2 will take grid[i][c1] and will try to explore other possible area.

"""
