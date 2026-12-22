
class Solution:
    def mctFromLeafValues(self, arr: list[int]) -> int:
        # Top Down Approach
        
        n=len(arr)
        # st = SparseTable(arr)
        # def dfs(i,j):
        #     if i==j:
        #         return 0
        #     if j-i ==1:  
        #         return arr[i]*arr[j]

        #     min_ele = float("inf")
        #     for k in range(i+1,j+1):
        #         # print(i,j,k)
        #         min_ele = min(min_ele,st.query(i,k-1)*st.query(k,j)+dfs(i,k-1)+dfs(k,j))

        #     return min_ele
        # return dfs(0,n-1)

        #Bottom up Approach

        
        # dp = [[float("inf")]*n for _ in range(n)]

        # for i in range(n-1,-1,-1):
        #     dp[i][i]=0
        #     for j in range(i+1,n):
        #         for k in range(i+1,j+1):
        #             # print(i,k,j)
        #             dp[i][j] = min(dp[i][j],st.query(i,k-1)*st.query(k,j)+dp[i][k-1]+dp[k][j])

        # # print(dp)
        # return dp[0][n-1]

        # Greedy Algorithm

        """
         In the dp solution we are merging the two adjacent tree/leaf and that becomes one tree by taking max(left)*max(right).
         so if we see an element left>x<right , then that element will get absorbed to either left subtree or right subtree eventually.

         sooner its the better cause eventually left and right will grow larger by absorbing more elements and the multiplication will
         increase the total cost.

         hence best is to get the min of the two subTree and get it multiplied so cost = x*min(left_subtree,right_subtreee)

         we can use monotonic stack to get the valley where st[-1] <= mum and get it multiplied and remove the valley 
         
        """

        result=0
        st=[float("inf")]

        for num in arr:
            if st[-1] <= num:
                
                while st[-1] <= num:
                    result += st.pop()*min(st[-1],num)
            st.append(num)

        while len(st) > 2:
            result += st.pop()*st[-1]

        return result
                

        
class SparseTable:
    def __init__(self,arr: list[int]):
        self.n=len(arr)
        self.max_k = self.n.bit_length()
        self.st = [[0]*self.n for _ in range(self.max_k)]
        self.st[0] = arr[:]

        for k in range(1,self.max_k):
            step = 1 << (k-1)
            limit = self.n - (1<<k)+1
            for i in range(limit):
                self.st[k][i] = max(self.st[k-1][i],self.st[k-1][i+step])
        

    def query(self,l,r) -> int:
        if l > r or l<0 or r>=self.n:
            return -1
        length = r-l+1
        k = length.bit_length()-1
        return max(self.st[k][l],self.st[k][r-(1<<k)+1])               


if __name__ == "__main__":
    solution = Solution()
    print(solution.mctFromLeafValues([6,2,4]))


"""
                    6,2,4


                    dfs(0,2)  return min(32,36) = 32

                    k=0   k=1
                  /        \   
              
6*4+dfs(0,0)+dfs(1,2)           dfs(0,1)+dfs(2,2)+6*4                      
                    
return 24+8                       return 24+12                  
                    
                    
                    
                    
                    
"""
