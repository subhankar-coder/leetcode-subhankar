import heapq

class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        min_heap,current_max,min_diff = [],float("-inf"),float("inf")
        result = []
        for i in range(len(nums)):
            current_max = max(current_max,nums[i][0])
            heapq.heappush(min_heap, (nums[i][0],i,0))

        while min_heap:
            current_min,min_list,current_idx = heapq.heappop(min_heap)
            current_diff = current_max - current_min

            # print(current_min,min_list,current_idx, current_max, current_diff)
            if current_diff < min_diff:
                result=[current_min,current_max]
                min_diff = current_diff
            if len(nums[min_list]) <= current_idx+1:
                break
            next_ele = nums[min_list][current_idx+1]
            current_max = max(current_max, next_ele)
            heapq.heappush(min_heap,(next_ele,min_list,current_idx+1))

        return result

if __name__ == '__main__':
    solution = Solution()
    print(solution.smallestRange(nums =[[1,2,3],[1,2,3],[1,2,3]]))


"""
    [[4,10,15,24,26],[0,9,12,20],[5,18,22,30]]
    min_heap = [], current_max = float("-inf"), current_min = float("inf")

    from every list we will put one element and will check the smallest ele, also will keep track of the max_ele
    if the current diff is greater than the previous diff then pop the smallest element and will increase the counter and 
    put next element in the heap

    min_heap = [0,4,5], max_ele = 5
    pop - 0, min_ele=0, range [0,5], diff = 5, res [0,5]
    push 9 
    min_heap = [4,5,9], max_ele = 9
    pop-4, min_ele=4, range = [4,9], diff = 5, res [0,5] ( a<c)
    push 10
    min_heap = [5,9,10], max_ele = 10
    pop-5, min_ele=5, range= [5,10], diff =5, res [0,5]  (a<c)

    push 18
    min_heap = [9,10,18], max_ele = 18
    pop-9, min_ele = 9, range[9,18], diff = 9, res [0,5] ( 5 < 9)

    push 12
    min_heap = [10,12,18], max_ele = 18
    pop-9, min_ele=10, range[10,18], diff = 8, res [0,5] (5 < 8)

    push 15
    min_heap = [12,15,18], max_ele = 18
    pop -12 , min_ele = 12, range [12,18], diff = 6, res [ 0,5] (5 < 6)

    push 20
    min_heap = [15,18,20], max_ele = 20
    pop - 15, min_ele = 15, range [ 15, 20], diff = 5 res [0,5] ( a < c)

    push 24
    min_heap = [18,20,24], max_ele = 24
    pop - 18, min_ele = 18, range [ 18, 24], diff = 6, res [ 0,5] ( 6 < 5)

    push 22
    min_heap = [20,22,24], max_ele = 24
    pop - 20, min_ele = 20, range [ 20, 24], diff = 4, res [ 20, 24] ( 4 > 5)

    2nd list index is over so stop , answer [20,24]
"""
