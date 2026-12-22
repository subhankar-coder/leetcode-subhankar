class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        len1,len2 = len(str1),len(str2)
        # def dfs(i,j):
        #     if i==len1 and j==len2:
        #         return ""
        #     elif i == len1:
        #         return str2[j:]
        #     elif j == len2:
        #         return str1[i:]
        #     if str1[i] == str2[j]:
        #         return str1[i]+dfs(i+1,j+1)
        #     else:
        #         return min(str1[i]+dfs(i+1,j),str2[j]+dfs(i,j+1),key=len)
        # return dfs(0,0)
        #

        dp = [[0]*(len1+1) for _ in range(len2+1)]
        for i in range(1,len1+1):
            dp[0][i]=i
        for i in range(1,len2+1):
            dp[i][0]=i

        for i in range(1,len2+1):
            for j in range(1,len1+1):
                dp[i][j] = dp[i-1][j-1]+1 if str1[j-1] == str2[i-1] else min(dp[i-1][j],dp[i][j-1])+1
        # print(dp)

        i,j,res = len2,len1,""
        while i >0 or j >0:
            if i==0 and j >0:
                res = str1[j-1]+res
                j-=1
                continue
            if j==0 and i >0:
                res = str2[i-1]+res
                i-=1
                continue
            
            if str1[j-1] == str2[i-1]:
                res = str1[j-1]+res
                i-=1
                j-=1
            elif dp[i-1][j] < dp[i][j-1]:
               res = str2[i-1]+res
               i-=1
            elif dp[i][j-1] < dp[i-1][j]:
               res = str1[j-1]+res
               j-=1

        return res


if __name__ == "__main__":
    solution = Solution()
    print(solution.shortestCommonSupersequence(str1 = "abac", str2 = "cab"))



"""
str1 = abac, str2 = cab

        dfs(0,0,"")
            |
        str1[0] != str2[0]
        /                 \
     dfs(1,0,"a")                                     dfs(0,1,"c")
str1[1] != str2[0]                                 str1[0] == str2[1]
    /              \                                       |
dfs(2,0,            dfs(1,1,"ac")                       dfs(1,2,"ca")
"ab")        str1[1]!=str2[1]                      str1[1] == str2[2]
str1[2]!=str2[0]     /      \                              |
 /          \     dfs(2,1)  dfs(1,2)                   dfs(2,3,"cab")
dfs(3,0,"aba")   dfs(2,1,"abc")                        return cabac
str1[3]==str2[0]      str1[2] == str2[1]
    |                       |
dfs(4,1,                 dfs(3,2,"abca")
"abac")                    str1[3]!=str2[2]
    |                     /              \
return                dfs(4,2)         dfs(3,3, "abcab")
"abacab"             return             str1[3]!=str2[3]
                     "abacab"          /               \
                                    dfs(4,3           dfs(3,4)
                                    "abcabc"           "abcabc"


str1 = abac, str2 = cab

  0 a b a c
0 0 1 2 3 4
c 1 2 3 4 4
a 2 2 3 4 5
b 3 3 3 4 5

c -> min(4,5) -> a -> min(3,4) -> b -> (b=b) -> a (a=a) -> c
3,4
min((3,3), (2,4))
str1[i-2] = str1[2] = a
3,3
min((3,2),(2,3))
str1[i-2] = str1[1] = b
3,2
str2[2] == str1[1]
"""
