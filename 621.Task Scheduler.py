from collections import Counter

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        # freq = Counter(tasks)
        # maxFreq = max(freq.values())
        # maxCounter = sum(1 for count in freq.values() if count == maxFreq)

        # return max(len(tasks),(maxFreq-1)*(n+1)+maxCounter)




if __name__ == '__main__':
    solution = Solution()
    print(solution.leastInterval(tasks = ["A","A","A","B","B","B"], n = 2))
