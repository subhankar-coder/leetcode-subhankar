class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        kv = {}
        for i,val in enumerate(nums):
            if val in kv:
                return [kv[val],i]
            kv[target-val]=i
        return []

if __name__ == '__main__':
    solution = Solution()
    print(solution.twoSum(nums = [2,7,11,15], target = 9))