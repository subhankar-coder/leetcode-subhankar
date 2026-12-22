class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        m,n = len(heights),len(heights[0])
        direction=[-1,1]
        
        s =set()
        
        def dfs(i,j):
            if 0<=i<m and 0<=j<n:
                # print(i,j)
                
                if (i,j) in s:
                    
                    return  
                s.add((i,j))
                for d in direction:
                    if 0<= i+d <m and heights[i][j] <= heights[i+d][j]:
                        dfs(i+d,j)
                for d in direction:
                    if 0<= j+d <n and heights[i][j] <= heights[i][j+d]:
                        dfs(i,j+d)
            
        for i in range(n):
            if (0,i) not in s:
                dfs(0,i)
        for i in range(m):
            if (i,0) not in s:
                dfs(i,0)
        s_pacific = s
        s=set()
        for i in range(n):
            if (m-1,i) not in s:
                dfs(m-1,i)
        for i in range(m):
            if (i,n-1) not in s:
                dfs(i,n-1)

        s.intersection_update(s_pacific)
        return list(list(ele) for ele in s)


if __name__ == "__main__":
    solution = Solution()
    print(solution.pacificAtlantic(heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]))
