"""
494. Target Sum
Difficulty: Medium
https://leetcode.com/problems/target-sum/

──────────────────────────────────────────────────

You are given an integer array nums and an integer target.

You want to build an expression out of nums by adding one of the
symbols '+' and '-' before each integer in nums and then concatenate
all the integers.

• For example, if nums = [2, 1], you can add a '+' before 2 and a
'-' before 1 and concatenate them to build the expression "+2-1".

Return the number of different expressions that you can build, which
evaluates to target.



Example 1:

Input: nums = [1,1,1,1,1], target = 3
Output: 5
Explanation: There are 5 ways to assign symbols to make the sum of
nums be target 3.
-1 + 1 + 1 + 1 + 1 = 3
+1 - 1 + 1 + 1 + 1 = 3
+1 + 1 - 1 + 1 + 1 = 3
+1 + 1 + 1 - 1 + 1 = 3
+1 + 1 + 1 + 1 - 1 = 3

Example 2:

Input: nums = [1], target = 1
Output: 1



Constraints:

        • 1 <= nums.length <= 20

        • 0 <= nums[i] <= 1000

        • 0 <= sum(nums[i]) <= 1000

        • -1000 <= target <= 1000
"""

from functools import cache


class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n = len(nums)

        # @cache
        # def dfs(i, sm):
        #     if i == n:
        #         return 1 if sm == target else 0

        #     return dfs(i + 1, sm + nums[i]) + dfs(i + 1, sm - nums[i])

        # return dfs(0, 0)


        # Bottom Up Approach
        #
        # if we try to solve this problem using DP table the main problem comes is the bound
        # it can go form index-nums[i] to index+nums[i]
        #
        # if we can count number of wasys to reach a positive number so that positive-negetive = target then
        # for every positive we have the same negetive and that exact same number way we can achieve the target
        # 
        # let positive elements in the array - p and negetive elements - n
        # p+n=total, p-n =target
        # p = (total+target)//2
        #
        # now we need to find all the subArray whose sum is p
        #
        total=sum(nums)
        if abs(target) > total or (total+target)%2!=0:
            return 0
        p = (total+target) >> 1
        dp = [[0] * (p+1) for _ in range(n + 1)]
        dp[0][0] = 1
        for i in range(1, n + 1):
            for j in range(p+1):
                # print(i,j)
                dp[i][j] = (dp[i - 1][j - nums[i - 1]] if j >= nums[i-1] else 0) + dp[i - 1][j]
        # print(dp,p)
        return dp[-1][-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.findTargetSumWays(nums=[1,1,1,1,1], target=3))

"""
"""
