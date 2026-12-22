class Solution:
    def kthSmallestPrimeFraction(self, arr: list[int], k: int) -> list[int]:
        left,right=0.0,1.0
        def count_smaller_fraction(mid):
            count,j=0,1
            for i in range(0,len(arr)-1):
                while j<len(arr) and arr[i] > mid*arr[j]:
                    j+=1
                count += len(arr)-j
                # print(count,j)
            # print(mid,count)
            return count
        while right-left > 1e-9:
            mid = (left+right)/2 
            if count_smaller_fraction(mid) < k:
                left = mid
            else:
                right = mid
        # return right

        best_num,best_denum,max_val,j = 0,1,0.0,1
        for i in range(len(arr)-1):
            if j <= i: j=i+1
            while j< len(arr) and arr[i] >= right * arr[j]:
                j+=1
            if j < len(arr):
                val = arr[i]/arr[j]
                if val > max_val:
                    max_val=val
                    best_num,best_denum = arr[i],arr[j]

        return [best_num,best_denum]

if __name__ == "__main__":
    solution = Solution()
    print(solution.kthSmallestPrimeFraction(arr = [1,7], k = 1))


"""

arr = 1, 2, 3, 5
k = 3

left=0, right = 1.0
mid = 0.5

a[i]/a[j] <= mid
a[i] <= mid*a[j] (i < j)

i=0,j=3
arr[i]=1, arr[j]=5
1 <= 0.5*5 = true
1 <= 0.5*3 = true
1 <= 0.52 = true

2 <= 0.5*3 = false


"""
