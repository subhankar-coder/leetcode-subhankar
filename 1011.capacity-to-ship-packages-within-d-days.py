class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left,right=max(weights),sum(weights)
        def count_days_to_ship_with_k_capacity(k):
            count,capacity=1,k
            for weight in weights:
                if weight > capacity:
                    
                    capacity = k-weight
                    count+=1
                else:
                    capacity-=weight
            return count

        while left < right:
            mid = (left+right) >> 1
            if count_days_to_ship_with_k_capacity(mid) > days:
                left=mid+1
            else:
                right=mid
        return right

if __name__ == '__main__':
    solution = Solution()
    print(solution.shipWithinDays(weights =[1,2,3,1,1], days = 4))
