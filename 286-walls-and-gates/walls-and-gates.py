from collections import deque

class Solution:
    def wallsAndGates(self, rooms: list[list[int]]) -> None:
        """
        Do not return anything, modify rooms in-place instead.
        """
        INF = 2147483647
        dq = deque()
        m,n,directions = len(rooms),len(rooms[0]),[(1,0),(-1,0),(0,1),(0,-1)]
        for i in range(m):
            for j in range(n):
                if rooms[i][j]==0:
                    dq.append((i,j,0))
        while dq:
            r,c,cost = dq.popleft()
            for mr,nc in directions:
                if 0<=r+mr< m and 0<=c+nc < n and rooms[r+mr][c+nc]==INF:
                    rooms[r+mr][c+nc]=cost+1
                    dq.append((r+mr,c+nc,cost+1))

        # print(rooms)




if __name__ == '__main__':
    solution = Solution()
    print(solution.wallsAndGates([[2147483647,-1,0,2147483647],[2147483647,2147483647,2147483647,-1],[2147483647,-1,2147483647,-1],[0,-1,2147483647,2147483647]]))
