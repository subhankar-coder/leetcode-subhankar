"""
152. Maximum Product Subarray
Difficulty: Medium
https://leetcode.com/problems/maximum-product-subarray/

──────────────────────────────────────────────────

Given an integer array nums, find a subarray that has the largest
product, and return the product.

The test cases are generated so that the answer will fit in a 32-bit
integer.

Note that the product of an array with a single element is the value
of that element.



​​​​​​​Example 1:
Input: nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] has the largest product 6.

Example 2:

Input: nums = [-2,0,-1]
Output: 0
Explanation: The result cannot be 2, because [-2,-1] is not a
subarray.



Constraints:

	• 1 <= nums.length <= 2 * 10^4

	• -10 <= nums[i] <= 10

• The product of any subarray of nums is guaranteed to fit in a
32-bit integer.
"""

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n=len(nums)
        min_ele = max_ele = ans = nums[0]
        for i in range(1,n):
        	candidates = (max_ele*nums[i],nums[i],min_ele*nums[i])
        	max_ele = max(candidates)
        	min_ele = min(candidates)
        	ans = max(ans,max_ele)
        	print(max_ele,min_ele,ans)
        return ans

if __name__ == "__main__":
	solution = Solution()
	print(solution.maxProduct([2,3,-2,4]))


"""


"""
