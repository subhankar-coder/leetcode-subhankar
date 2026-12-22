from functools import cache


class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        R, C = len(dungeon), len(dungeon[0])

        @cache
        def dfs(i, j):
            if i >= R or j >= C:
                return float("inf")
            if i == R - 1 and j == C - 1:
                return max(1, 1 - dungeon[i][j])
            next_need = min(dfs(i + 1, j), dfs(i, j + 1))
            return max(1, next_need - dungeon[i][j])

        return dfs(0, 0)


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.calculateMinimumHP(dungeon=[[-2, -3, 3], [-5, -10, 1], [10, 30, -5]])
    )
