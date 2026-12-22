from collections import deque

class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        m,n,dq = len(mat),len(mat[0]),deque()
        result,directions = [[0]*n for _ in range(m)],[(-1,0),(1,0),(0,-1),(0,1)]
        for i in range(m):
            for j in range(n):
                if mat[i][j]==0:
                    dq.append((i,j,0))
        while dq:
            r,c,value = dq.popleft()
            for mr,nc in directions:
                if 0<=r+mr<m and 0<=c+nc<n and mat[r+mr][c+nc]==1:
                    mat[r+mr][c+nc]=0
                    result[r+mr][c+nc]=value+1
                    dq.append((r+mr,c+nc,value+1))
        return result





if __name__ == '__main__':
    solution = Solution()
    print(solution.updateMatrix(mat = [[0,0,0],[0,1,0],[1,1,1]]))
