class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        left,right = max(nums),sum(nums)
        def count_subarray_with_sum_eqs_mid(mid):
            count,sum=1,0
            for num in nums:
                if sum+num <= mid:
                    sum+=num
                else:
                    sum=num
                    count+=1
            return count

        while left < right:
            mid = (left+right) >> 1
            if count_subarray_with_sum_eqs_mid(mid) > k:
                left = mid+1
            else:
                right=mid

        return right


if __name__ == '__main__':
    solution = Solution()
    print(solution.splitArray(nums = [7,2,5,10,8], k = 2))


"""
    nums - 7 2 5 10 8, k = 2
    left = 10, right = 32
    mid = 42/2 = 21

    question comes now can  we split the array into k subarrays having max sum mid

    counter function - we will go over and do sum for sum+nums[i] <= mid
    else, sum = nums[i], split+=1

    if split > K -> left = mid+1, else right = mid


"""
