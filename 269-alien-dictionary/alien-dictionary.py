from collections import defaultdict,deque

class Solution:
    def alienOrder(self, words: List[str]) -> str:
        adj={ch:set() for word in words for ch in word}
        # for word in words:
        #   for i in range(len(word)-1):
        #       adj[word[i]].add(word[i+1])

        for i in range(len(words)-1):
            if len(words[i]) > len(words[i+1]) and words[i].startswith(words[i+1]):
                return ""
            for ch1,ch2 in zip(words[i],words[i+1]):
                adj[ch1]
                if ch1!=ch2:
                    adj[ch1].add(ch2)
                    adj[ch2]
                    isSame = False
                    break
        # print(adj)
        # n=len(adj)
        indegree=defaultdict(int)
        for key,value in adj.items():
            indegree[key]
            if value:
                for ele in value:
                    indegree[ele]+=1
        result=[]
        dq=deque(key for key,value in indegree.items() if value==0)
        while dq:
            item = dq.popleft()
            result.append(item)
            for ele in adj[item]:
                indegree[ele]-=1
                if indegree[ele]==0:
                    dq.append(ele)
        return ''.join(result) if len(result)==len(adj) else ""
                    
             

if __name__ == "__main__":
    solution = Solution()
    print(solution.alienOrder(words=["ab","adc"]))

"""
    ab, adc
    word1[0]==word2[0]

"""

