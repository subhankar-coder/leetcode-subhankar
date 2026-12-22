from collections import deque


class Solution:
    def shortestBridge(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (-1, 0), (1, 0)]
        dq = deque()

        def dfs(r, c):
            if 0 <= r < m and 0 <= c < n and grid[r][c] == 1:
                grid[r][c] = 2
                dq.append((r, c, 0))
                for mr, nc in directions:
                    dfs(r + mr, c + nc)

        found = False
        for i in range(m):
            if found:
                break
            for j in range(n):
                if grid[i][j] == 1:
                    dfs(i, j)
                    found = True
                    break
        # print(grid,dq)
        max_value = float("inf")
        while dq:
            r, c, v = dq.popleft()
            for mr, nc in directions:
                if 0 <= r + mr < m and 0 <= c + nc < n:
                    if grid[r + mr][c + nc] == 0:
                        grid[r + mr][c + nc] = 3
                        dq.append((r + mr, c + nc, v + 1))
                    elif grid[r + mr][c + nc] == 1:
                        max_value = min(max_value, v)

        return max_value


if __name__ == "__main__":
    solution = Solution()
    print(solution.shortestBridge(grid=[[0, 1, 0], [0, 0, 0], [0, 0, 1]]))
