class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        nums.sort()
        left,right = 0,nums[-1]-nums[0]

        def count_pair_distance_sme_mid(mid):
            count,j=0,1
            for i in range(len(nums)-1):
                while j<len(nums) and nums[j]-nums[i] <= mid:
                    j+=1
                count += (j-i-1)
            return count
        while left < right:
            mid = (left+right) >> 1
            if count_pair_distance_sme_mid(mid) < k:
                left  = mid+1
            else:
                right = mid
        return right

if __name__ == '__main__':
    solution = Solution()
    print(solution.smallestDistancePair(nums = [1,6,1], k = 3))


"""
nums = 1,1,3 , k=1
left=0,right=2
mid = 1

how to count how many ele are having distance smaller than eqs mid?
pick every element i , and do nums[i]+mid and get the upperbound 

i=0, nums[i]+mid = 2
bisect_right(2) = 2
so we have total 2-i-1 = 1 pair diff <= mid

i=1, nums[i]+mid = 2
bisect_right(2) = 2
so we have 2-i-1 = 0 pair diff <=mid

hence 1 pair diff <=mid

right = mid-1=0

"""
