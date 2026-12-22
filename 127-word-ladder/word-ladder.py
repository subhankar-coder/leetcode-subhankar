from collections import deque
import string
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        # if endWord not in wordList:
        #     return 0
        st = set(wordList)
        dq = deque([(beginWord,1)])
        while dq:
            curr_word,cost = dq.popleft()
            # print(curr_word,cost,st)
            for i in range(len(curr_word)):
                # print("going for char at",i)
                for char in string.ascii_lowercase:
                    next_word = curr_word[:i]+char+curr_word[i+1:]
                    # print(next_word)
                    if next_word in st:
                        if next_word==endWord:
                            return cost+1
                        st.discard(next_word)
                        dq.append((next_word,cost+1))
                        # print(dq)
        return 0



if __name__ == '__main__':
    solution = Solution()
    print(solution.ladderLength(beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]))
