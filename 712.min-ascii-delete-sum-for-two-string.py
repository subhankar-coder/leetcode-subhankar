class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        len1,len2 = len(s1),len(s2)
        # def dfs(i,j) -> int:
        #     if i == len1:
        #         return sum(map(ord,s2[j:]))
        #     if j == len2:
        #         return sum(map(ord,s1[i:]))
        #     if s1[i]!=s2[j]:
        #         return  min(ord(s1[i])+dfs(i+1,j), ord(s2[j])+dfs(i,j+1))
        #     else:
        #         return dfs(i+1,j+1)
        # return dfs(0,0)
        # 

        dp = [[0]*(len2+1) for _ in range(len1+1)]
        for i in range(1,len2+1):
            dp[0][i] = sum(map(ord,s2[0:i]))

        for i in range(1,len1+1):
            dp[i][0] = sum(map(ord,s1[0:i]))

        for i in range(1,len1+1):
            for j in range(1,len2+1):
                dp[i][j]= dp[i-1][j-1] if s1[i-1]==s2[j-1] else min(ord(s1[i-1])+dp[i-1][j], ord(s2[j-1])+dp[i][j-1])

        return dp[len1][len2]


if __name__ == "__main__":
    solution = Solution()
    print(solution.minimumDeleteSum(s1 = "delete", s2 = "leet"))