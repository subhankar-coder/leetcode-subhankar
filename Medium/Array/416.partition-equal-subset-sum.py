"""
416. Partition Equal Subset Sum
Difficulty: Medium
https://leetcode.com/problems/partition-equal-subset-sum/

──────────────────────────────────────────────────

Given an integer array nums, return true if you can partition the
array into two subsets such that the sum of the elements in both
subsets is equal or false otherwise.



Example 1:

Input: nums = [1,5,11,5]
Output: true
Explanation: The array can be partitioned as [1, 5, 5] and [11].

Example 2:

Input: nums = [1,2,3,5]
Output: false
Explanation: The array cannot be partitioned into equal sum subsets.



Constraints:

        • 1 <= nums.length <= 200

        • 1 <= nums[i] <= 100
"""

from functools import cache


class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total, n = sum(nums), len(nums)
        # @cache
        # def dfs(i,curr):
        # 	if i >= n:
        # 		return False
        # 	if curr == total-curr:
        # 		return True
        # 	if curr > total-curr:
        # 		return False
        # 	return dfs(i+1,curr+nums[i]) or dfs(i+1,curr)
        # return dfs(0,0)
        #
        # Bottom Up DP
        #
        if total % 2 == 1:
            return False
        dp = [[False] * ((total // 2) + 1) for _ in range(n + 1)]
        dp[0][0] = True
        for i in range(1, n + 1):
            for j in range((total // 2) + 1):
                dp[i][j] = (
                    dp[i - 1][j]
                    if nums[i - 1] > j
                    else dp[i - 1][j - nums[i - 1]] or dp[i - 1][j]
                )  # Either take this element or not take if not taken then will see what was the value just row above.
        # print(dp)
        return dp[-1][-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.canPartition([2, 2, 1, 1]))

"""
		0 1 2 3 4 5 6 7 8 9 10 11
	  0	T F F F F F F F F F  F  F 
	  1 T T F F F F F F F F  F  F
	  5 T T F F F T T F F F  F  F
	 11 T T F F F T T F F F  F  F
	  5 T T F F F T T F F F  T  T  
	
"""
