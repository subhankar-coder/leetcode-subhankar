from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m,n = len(grid),len(grid[0])
        dq,directions,result,oneCount = deque(),[-1,1],0,0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==2:
                    dq.append((i,j,0))
                elif grid[i][j]==1:
                    oneCount+=1

        while dq:
            r,c,value=dq.popleft()
            result=max(result,value)
            for d in directions:
                if 0<=r+d<m and grid[r+d][c]==1:
                    oneCount-=1
                    grid[r+d][c]=2
                    dq.append((r+d,c,value+1))
                if 0<=c+d<n and grid[r][c+d]==1:
                    oneCount-=1
                    grid[r][c+d]=2
                    dq.append((r,c+d,value+1))
        return result if oneCount==0 else -1








if __name__ == '__main__':
    solution = Solution()
    print(solution.orangesRotting(grid = [[2,1,1],[0,1,1],[1,0,1]]))


