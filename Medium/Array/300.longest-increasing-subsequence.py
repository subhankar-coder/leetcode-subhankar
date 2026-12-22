"""
300. Longest Increasing Subsequence
Difficulty: Medium
https://leetcode.com/problems/longest-increasing-subsequence/

──────────────────────────────────────────────────

Given an integer array nums, return the length of the longest
strictly increasing subsequence.



Example 1:

Input: nums = [10,9,2,5,3,7,101,18]
Output: 4
Explanation: The longest increasing subsequence is [2,3,7,101],
therefore the length is 4.

Example 2:

Input: nums = [0,1,0,3,2,3]
Output: 4

Example 3:

Input: nums = [7,7,7,7,7,7,7]
Output: 1



Constraints:

        • 1 <= nums.length <= 2500

        • -10^4 <= nums[i] <= 10^4



Follow up: Can you come up with an algorithm that runs in O(n log(n))
time complexity?
"""

from bisect import bisect_left


class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # n = len(nums)
        # dp = [1] * (n)
        # for i in range(1, n):
        #     for j in range(i):
        #         if nums[j] < nums[i]:
        #             dp[i] = max(dp[i], 1 + dp[j])
        # return max(dp)

        # Monotonically Increasing Greedy
        #
        n = len(nums)
        dp = []
        for i in range(0, n):
            if not dp or nums[i] > dp[-1]:
                dp.append(nums[i])
            else:
                next_i = bisect_left(dp, nums[i])
                dp[next_i] = nums[i]

        return len(dp)


if __name__ == "__main__":
    solution = Solution()
    print(solution.lengthOfLIS([0, 1, 0, 3, 2, 3]))
