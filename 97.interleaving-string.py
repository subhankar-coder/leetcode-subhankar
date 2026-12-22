class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        len1,len2,len3 = len(s1),len(s2),len(s3)
        if len1+len2 != len3:
            return False
#         def dfs(i,j):
# 
#             if i == len1:
#                 return s3[i+j:] == s2[j:]
#             if j == len2:
#                 return s3[i+j:] == s1[i:]
#             if s1[i]!=s3[i+j] and s2[j]!= s3[i+j]:
#                 return False
#             elif s1[i]!=s3[i+j]:
#                 return dfs(i,j+1)
#             elif s2[j]!=s3[i+j]:
#                 return dfs(i+1,j)
#             else:
#                 return dfs(i+1,j) or dfs(i,j+1)
# 
# 
#         return dfs(0,0)

        dp = [[False]*(len1+1) for _ in range(len2+1)]
        dp[0][0]=True
        for i in range(1, len1+1):
            dp[0][i] = s1[:i] == s3[:i]
        for i in range(1,len2+1):
           dp[i][0] = s2[:i] == s3[:i]
        
        for i in range(1,len2+1):
            for j in range(1,len1+1):
                dp[i][j] = (s1[j-1]==s3[i+j-1] and dp[i][j-1]) or ( s2[i-1] == s3[i+j-1] and dp[i-1][j])

        print(dp)

        return dp[len2][len1]
if __name__ == "__main__":
    solution = Solution()
    print(solution.isInterleave(s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac"))



"""
     01234        01234       0123456789
s1 = aa|b|c|c,  s2 = d|b|bca, s3 = aa|d|b|b|c|bca|c

len1 = 5, len2 = 5, len3 = 10

i=0,      j=0
    dfs(0,0)
s2[0] != s3[0] and s1[0] = s3[0]     a
        |
    dfs(1,0)
    s2[0] != s3[1] and s1[1] = s3[1]  a
        |
    dfs(2,0)
    s1[2]!=s3[2] and s2[0] = s3[2]  d
        |
  b  dfs(2,1)
    s1[2]=s3[2] and s2[1] = s3[2]
      /                         \
    dfs(3,1)  true                 dfs(2,2)
 b  s1[3]!=s3[4]
        |
c   dfs(3,2) true
   s2[2] != s3[5]
        |
 b  dfs(4,2) true
   s1[4] != s3[6]
        |
   dfs(4,3) true c
   s1[4] = s2[3] = s3[7]
   /                     \
dfs(5,3) false           dfs(4,4) true a
i==len1 &           s1[4] != s3[8]
s2[3:]!=s3[8:]            |
return False          dfs(4,5) c
                    j==len2 &
                    s1[4:] == s3[9:]
                    return True



s1 =ef, s2 = gh, s3 = ehgf

        dfs(0,0)
        s2[0]!=s3[0]
            |
        dfs(1,0) False
        s1[1]!=s3[1]!=s2[0]
        return False


s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac"





"""
