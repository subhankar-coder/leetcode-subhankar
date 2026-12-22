 class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # Top Down Approach
        # sLen,pLen = len(s),len(p)
        # cache = {}
        # def dfs(i,j) -> bool:
        #     nonlocal cache
        #     key = f"{i}_{j}"
        #     if key in cache:
        #         return cache[key]
        #     if pLen == j:
        #         return sLen == i
        #     first_match = i<sLen and (s[i]==p[j] or p[j]=='.')
        #     if j+1 < pLen and p[j+1]=='*':
        #        cache[key] = dfs(i,j+2) or ( first_match and dfs(i+1,j))
        #        return cache[key]
        #     else:
        #         cache[key] = (first_match and dfs(i+1, j+1))
        #         return cache[key]
        # return dfs(0,0)

        # Bottom Up Approach
        sLen, pLen = len(s), len(p)
        dp = [[False] * (sLen + 1) for _ in range(pLen + 1)]
        dp[0][0] = True
        for i in range(2, pLen + 1):
            if p[i - 1] == "*":
                dp[i][0] = dp[i - 2][0]
        for i in range(1, pLen + 1):
            for j in range(1, sLen + 1):
                if s[j - 1] == p[i - 1] or p[i - 1] == ".":
                    dp[i][j] = dp[i - 1][j - 1]
                elif p[i - 1] == "*":
                    # print(s[j-1],p[i-2])
                    dp[i][j] = dp[i - 2][j] or (s[j - 1] == p[i - 2] and dp[i][j - 1])
        # print(dp)
        return dp[pLen][sLen]


if __name__ == "__main__":
    solution = Solution()
    print(solution.isMatch(s="aa", p="a"))

"""
i = 0, j=0
s = aa, p = a*
        func(0,0) -> True or False -> True
first_match = s[i] == p[j] = True

j+1 < pLen and p[j+1] == '*' = True

        /                    \
 func(i,j+2)              func(i+1,j) True or False -> True
 i=0, j=2               i=1, j=0
 j==plen -> sLen != i   first_match = s[1] == p[0] = True
 return False           j+1 < pLen and p[j+1] == '*' -> True
                         /                          \
                    func(1,2)->false              func(2,0) -> True or False -> True
                                            first_match = i == sLen -> false
                                               /              \
                                           func(2,2)          false ( as first_match = False)
                                              True  



Bottom Up Approach

   0  a  a
0  T  F  F
a  F  T  F  
*  T  T  T

dp[2][1] = dp[j-2][i] or (s[i] == p[j-1] and dp[j][i-1])

"""
