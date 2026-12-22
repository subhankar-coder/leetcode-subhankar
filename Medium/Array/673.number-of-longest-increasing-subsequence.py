"""
673. Number of Longest Increasing Subsequence
Difficulty: Medium
https://leetcode.com/problems/number-of-longest-increasing-subsequence/

──────────────────────────────────────────────────

Given an integer array nums, return the number of longest increasing
subsequences.

Notice that the sequence has to be strictly increasing.



Example 1:

Input: nums = [1,3,5,4,7]
Output: 2
Explanation: The two longest increasing subsequences are [1, 3, 4, 7]
and [1, 3, 5, 7].

Example 2:

Input: nums = [2,2,2,2,2]
Output: 5
Explanation: The length of the longest increasing subsequence is 1,
and there are 5 increasing subsequences of length 1, so output 5.



Constraints:

        • 1 <= nums.length <= 2000

        • -10^6 <= nums[i] <= 10^6

        • The answer is guaranteed to fit inside a 32-bit integer.
"""

from functools import cache


class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        n = len(nums)

        # @cache
        # def largestLIS(idx, prev_idx):
        #     if idx == n:
        #         return 0
        #     res = largestLIS(idx + 1, prev_idx)
        #     if prev_idx == -1 or nums[prev_idx] < nums[idx]:
        #         res = max(res, 1 + largestLIS(idx + 1, idx))
        #     return res

        # largest_lis = largestLIS(0, -1)

        # @cache
        # def numberOfLargestLIS(idx, prev_idx, l):
        #     if l == 0:
        #         return 1
        #     if idx == n:
        #         return 0
        #     res = numberOfLargestLIS(idx + 1, prev_idx, l)
        #     if prev_idx == -1 or nums[prev_idx] < nums[idx]:
        #         res += numberOfLargestLIS(idx + 1, idx, l - 1)
        #     return res

        # return numberOfLargestLIS(0, -1, largest_lis)

        # Optimized recursion with both the best length and number of length at the same time
        #
        # @cache
        # def dfs(idx, prev_idx):
        #     if idx == n:
        #         return (0, 1)
        #     curr_len, curr_cnt = dfs(idx + 1, prev_idx)

        #     if prev_idx == -1 or nums[prev_idx] < nums[idx]:
        #         temp_len, temp_cnt = dfs(idx + 1, idx)
        #         if curr_len == temp_len + 1:
        #             curr_cnt += temp_cnt
        #         elif curr_len < temp_len + 1:
        #             curr_len = temp_len + 1
        #             curr_cnt = temp_cnt

        #     return (curr_len, curr_cnt)

        # return dfs(0, -1)[1]
        #
        #
        # Space Optimized Recursion
        #
        # @cache
        # def dfs(idx):
        #     best_len,best_count=1,1
        #     for j in range(idx):
        #         if nums[j] < nums[idx]:
        #             temp_len,temp_count = dfs(j)
        #             if best_len == temp_len+1:
        #                 best_count+= temp_count
        #             elif best_len < temp_len+1:
        #                 best_count = temp_count
        #                 best_len = temp_len+1
        #     return (best_len,best_count)

        # res_len,res_count=1,1
        # for i in range(1,n):
        #     temp_len,temp_count = dfs(i)
        #     if temp_len > res_len:
        #         res_len = temp_len
        #         res_count=temp_count
        #     elif res_len == temp_len:
        #         res_count+=temp_count

        # return res_count
        #
        #
        # 1D DP Bottom UP
        #
        dp=[1]*n
        cnt=[1]*n
        for i in range(1,n):
            for j in range(i):
                if nums[j] < nums[i]:
                    if dp[i] < 1+dp[j]:
                        dp[i]=1+dp[j]
                        cnt[i]=cnt[j]
                    elif dp[i] == 1+dp[j]:
                        cnt[i]+=cnt[j]

        max_ele = max(dp)
        return sum(c for c,l in zip(cnt,dp) if l==max_ele)
                


if __name__ == "__main__":
    solution = Solution()
    print(solution.findNumberOfLIS([1, 3, 5, 4, 7]))


"""

	
"""
