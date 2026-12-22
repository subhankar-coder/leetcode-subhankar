class Solution:
    def longestPalindrome(self, s: str) -> str:

        # Bottom up approach with substring length approach
#         n,result=len(s),s[0]
#         grid = [[0]*n for _ in range(n)]
#         for i in range(n):
#             grid[i][i]=1
#             if i < n-1 and s[i]==s[i+1]:
#                 grid[i][i+1] = 1
#                 result = s[i:i+2]
#
#         for i in range(2,n):
#             j=0
#             while j < n-i:
#                 if s[j]==s[j+i] and grid[j+1][i+j-1]:
#                     grid[j][j+i]=1
#                     result = s[j:j+i+1]
#                 j+=1
#
#         return result
#          
#         #Top to Bottom approach
#         n=len(s)
#         def dfs(i,j):
#             if i>=j:
#                 return True
#             if s[i]!=s[j]:
#                 return False
#             return dfs(i+1,j-1)
# 
#         left_boundary,right_boundary,max_len = -1,-1,0
#         for i in range(n):
#             for j in range(i,n):
#                 if j-i+1 > max_len and  dfs(i,j):
#                     max_len = j-i+1
#                     left_boundary,right_boundary = i,j
# 
#         return s[left_boundary:right_boundary+1]
# 
#         # Bottom Up approach without explicit length
# 
#         n,max_length,max_row,max_col=len(s),1,0,0
#         dp = [[False]*n for _ in range(n)]
# 
#         for i in range(n-1,-1,-1):
#             dp[i][i] = True
#             for j in range(i+1,n):
#                 if s[i] == s[j]:
#                     dp[i][j] = dp[i+1][j-1] or (j-i ==1)
#                     if dp[i][j] and j-i+1 > max_length:
#                         max_length,max_row,max_col=j-i+1,i,j
#         return s[max_row:max_col+1]

          # Bottom Up Approach 1D DP
          n = len(s)
          dp = [False]*n
          max_length,max_row,max_col = 1, 0,0
        
          for i in range(n-1,-1,-1):
            prev=False
            dp[i]=True
            for j in range(i+1,n):
                temp = dp[j]
                if s[i] == s[j]:
                    dp[j] = prev or j-i==1
                    if dp[j] and j-i+1 > max_length:
                        max_length,max_row,max_col = j-i+1,i,j
                else:
                    dp[j]=False
                prev=temp
          
          return s[max_row:max_col+1]    
if __name__ == '__main__':
    solution = Solution()
    print(solution.longestPalindrome("abbcccba"))

"""
      b a b a d
   b  1 0 1 0 0
   a    1 0 1 0
   b      1 0 0
   a        1 0
   d          1


     b a b a d
   b 1 1 3 3 3
   a 0 1 1 3 3 
   b 0 0 1 1 1
   a 0 0 0 1 1 
   d 0 0 0 0 1

     
"""
