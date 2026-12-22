class Solution:
    def kthElement(self, a, b, k):
        # code here
        m,n = len(a),len(b)
        if m > n:
            m,n = n,m
            a,b = b,a

        left,right = max(0,n-k),min(m,k)
        while left <= right:

            i = (left+right)//2
            j = k-i

            leftA = float("-inf") if i<=0 else a[i-1]
            rightA = float("inf") if i==m else a[i]
            leftB = float("-inf") if j <=0 else b[j-1]
            rightB = float("inf") if j ==n else b[j]

            if leftA <= rightB and leftB <=rightA:
                return max(leftA,leftB)
            elif leftA > rightB:
                right = i-1
            else:
                left = i+1



if __name__ == '__main__':
    solution = Solution()
    print(solution.kthElement(a = [2, 3, 6, 7, 9], b= [1, 4, 8, 10], k = 5))


"""
    m=4,n=5
    b = [2, 3, 6, 7, 9], a= [1, 4, 8, 10]
    left = 0, right = 4
    i = 2, j = 5-2 = 3
     1 4  | 8 10
    2 3 6 | 7 9 

    a = [1, 4, 8, 10, 12], b = [5, 7, 11, 15, 17], k = 6
    0<=j<=n,    j = k-i
    0<= k-i <=n
    0<= k-i, k-i<=n
    i <= k , i >= n-k
    n-k <=i <= k, 0<= i <=m
    max(0,n-k) <= i <= min(m,n-k) , higher boundary is till mininum can go m / n-k and min in where max we can start from 

    left = 0, right = 5
    i = 2, j = 6-2 = 4
    1 4 | 8 10 12
    5 7 11 15 | 17

    leftA > rightB:
        right = i -1
    leftB > rightA:
        left = i+1
    leftA < rightB and leftB < rightA:
        return max(leftA,leftB)

    left = 3, right = 5
    i = 4, j = 6-4 = 2


    1 4 8 10 | 12
    5 7 | 11 15 17 

    Rule: Multiple upper bound ( take min of them)
          Multiple lower bound ( take max of them)

"""
