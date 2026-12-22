
class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m,n,direction = len(board),len(board[0]),[-1,1]
        def dfs(i,j):
            if 0<=i<m and 0<=j<n and board[i][j]=="O":
                board[i][j]="T"
                for d in direction:
                    dfs(i+d,j)
                for d in direction:
                    dfs(i,j+d)
        for i in range(m):
            dfs(i,0)
            dfs(i,n-1)
        for i in range(n):
            dfs(0,i)
            dfs(m-1,i)
        mappings={"O":"X","T":"O"}
        for row in board:
            row[:]=[mappings.get(cell,cell) for cell in row]

if __name__ == '__main__':
    solution = Solution()
    print(solution.solve(board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]))

