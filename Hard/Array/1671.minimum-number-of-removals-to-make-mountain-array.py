"""
1671. Minimum Number of Removals to Make Mountain Array
Difficulty: Hard
https://leetcode.com/problems/minimum-number-of-removals-to-make-mountain-array/

──────────────────────────────────────────────────

You may recall that an array arr is a mountain array if and only if:

        • arr.length >= 3

• There exists some index i (0-indexed) with 0 < i < arr.length - 1
such that:

                • arr[0] < arr[1] < ... < arr[i - 1] < arr[i]

                • arr[i] > arr[i + 1] > ... > arr[arr.length - 1]




Given an integer array nums​​​, return the minimum number of elements
to remove to make nums​​​ a mountain array.



Example 1:

Input: nums = [1,3,1]
Output: 0
Explanation: The array itself is a mountain array so we do not need
to remove any elements.

Example 2:

Input: nums = [2,1,1,5,6,2,3,1]
Output: 3
Explanation: One solution is to remove the elements at indices 0, 1,
and 5, making the array nums = [1,5,6,3,1].



Constraints:

        • 3 <= nums.length <= 1000

        • 1 <= nums[i] <= 10^9

        • It is guaranteed that you can make a mountain array out of nums.
"""

from bisect import bisect_left


class Solution:
    def minimumMountainRemovals(self, nums: list[int]) -> int:
        n = len(nums)

        def get_lis(arr):
            
            tail, length = [], []
            for i in range(n):
                if not tail or arr[i] > tail[-1]:
                    tail.append(arr[i])
                    length.append(len(tail))
                else:
                    idx = bisect_left(tail, arr[i])
                    tail[idx] = arr[i]
                    length.append(idx + 1)
            # print(arr,length)
            return length

        # dp_fwd,dp_bwd=[1]*n,[1]*n
        # for i in range(1,n):
        # 	for j in range(i):
        # 		if nums[j] < nums[i]:
        # 			dp_fwd[i]=max(dp_fwd[i],1+dp_fwd[j])

        # # print(dp_fwd)

        # for i in range(n-2,-1,-1):
        # 	for j in range(n-1,i,-1):
        # 		if nums[i] > nums[j]:
        # 			dp_bwd[i]=max(dp_bwd[i],1+dp_bwd[j])

        # print(dp_bwd)
        #
        dp_fwd = get_lis(nums)
        dp_bwd = get_lis(nums[::-1])[::-1]

        # print(dp_fwd, dp_bwd)
        max_value = 0
        for i in range(1, n - 1):
            if dp_fwd[i] > 1 and dp_bwd[i] > 1:
                max_value = max(max_value, dp_fwd[i] + dp_bwd[i] - 1)

        # print(max_idx)
        return n - max_value


if __name__ == "__main__":
    solution = Solution()
    print(solution.minimumMountainRemovals([2, 1, 1, 5, 6, 2, 3, 1]))
