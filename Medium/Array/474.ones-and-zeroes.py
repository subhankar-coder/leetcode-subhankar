"""
474. Ones and Zeroes
Difficulty: Medium
https://leetcode.com/problems/ones-and-zeroes/

──────────────────────────────────────────────────

You are given an array of binary strings strs and two integers m and
n.

Return the size of the largest subset of strs such that there are at
most m 0's and n 1's in the subset.

A set x is a subset of a set y if all elements of x are also elements
of y.



Example 1:

Input: strs = ["10","0001","111001","1","0"], m = 5, n = 3
Output: 4
Explanation: The largest subset with at most 5 0's and 3 1's is
{"10", "0001", "1", "0"}, so the answer is 4.
Other valid but smaller subsets include {"0001", "1"} and {"10", "1",
"0"}.
{"111001"} is an invalid subset because it contains 4 1's, greater
than the maximum of 3.

Example 2:

Input: strs = ["10","0","1"], m = 1, n = 1
Output: 2
Explanation: The largest subset is {"0", "1"}, so the answer is 2.



Constraints:

        • 1 <= strs.length <= 600

        • 1 <= strs[i].length <= 100

        • strs[i] consists only of digits '0' and '1'.

        • 1 <= m, n <= 100
"""

from functools import cache


class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        count_list = [(s.count("0"), s.count("1")) for s in strs]
        L = len(strs)
        # @cache
        # def dfs(i, rem_m, rem_n):
        #     if i == L:
        #         return 0
        #     max_sum = dfs(i + 1, rem_m, rem_n)
        #     z, o = count_list[i]
        #     if z <= rem_m and o <= rem_n:
        #         max_sum = max(max_sum, 1 + dfs(i + 1, rem_m - z, rem_n - o))
        #     return max_sum

        # return dfs(0, m, n)

        # 3D dp solution

        # dp = [[[0]*(n+1) for _ in range(m+1)] for _ in range(L+1)]
        # for k in range(1,L+1):
        #     z,o = strs[k-1].count('0'),strs[k-1].count('1')
        #     for i in range(m+1):
        #         for j in range(n+1):
        #             skip,keep = dp[k-1][i][j],(1+dp[k-1][i-z][j-o]) if z <= i and o <= j else 0
        #             dp[k][i][j]=max(skip,keep)
        # return dp[-1][-1][-1]

        # 2D dp solution

        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for s in strs:
            z, o = s.count("0"), s.count("1")
            for i in range(m, z - 1, -1):
                for j in range(n, o - 1, -1):
                    dp[i][j] = max(dp[i][j], 1 + dp[i - z][j - o])

        return dp[-1][-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.findMaxForm(strs=["10", "0001", "111001", "1", "0"], m=5, n=3))
"""
    in this problem we have 3 state, i -> the current element, rem_m -> remaining zeros i can pick, rem_n -> remaining ones

    now , its a pick or non pick , if the number of zeros and ones of the current string is <= remaining zeros and ones
    we can safely pick the string and do dfs(i+1,rem_m-z,rem_n-o), to check the next posibilities.
    or, we can all together skip the current string and check next , dfs(i+1,rem_m,rem_n).

    in 3d dp we can create the 3D state of L*m*n and do the calculation.

    if we carefully notice the current state is only dependent on the previous row state , so we can use 2d dp of m*n to calculate
    the optimal value, we will be moving from right to left cause our current state depends on the [i-z][i-o] so overwritting
    the left first we will not get the value of the previous state.

    
"""
