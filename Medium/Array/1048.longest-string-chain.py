"""
1048. Longest String Chain
Difficulty: Medium
https://leetcode.com/problems/longest-string-chain/

──────────────────────────────────────────────────

You are given an array of words where each word consists of lowercase
English letters.

wordA is a predecessor of wordB if and only if we can insert exactly
one letter anywhere in wordA without changing the order of the other
characters to make it equal to wordB.

• For example, "abc" is a predecessor of "abac", while "cba" is not
a predecessor of "bcad".

A word chain is a sequence of words [word1, word2, ..., wordk] with k
>= 1, where word1 is a predecessor of word2, word2 is a predecessor of
word3, and so on. A single word is trivially a word chain with k == 1.

Return the length of the longest possible word chain with words
chosen from the given list of words.



Example 1:

Input: words = ["a","b","ba","bca","bda","bdca"]
Output: 4
Explanation: One of the longest word chains is
["a","ba","bda","bdca"].

Example 2:

Input: words = ["xbc","pcxbcf","xb","cxbc","pcxbc"]
Output: 5
Explanation: All the words can be put in a word chain ["xb", "xbc",
"cxbc", "pcxbc", "pcxbcf"].

Example 3:

Input: words = ["abcd","dbqca"]
Output: 1
Explanation: The trivial word chain ["abcd"] is one of the longest
word chains.
["abcd","dbqca"] is not a valid word chain because the ordering of
the letters is changed.



Constraints:

        • 1 <= words.length <= 1000

        • 1 <= words[i].length <= 16

        • words[i] only consists of lowercase English letters.
"""

from collections import defaultdict


class Solution:
    def longestStrChain(self, words: list[str]) -> int:
        words.sort(key=len)
        # print(words)

        # def isPredecessor(word1, word2):
        #     if len(word2) - len(word1) != 1:
        #         return False
        #     for i in range(len(word2)):
        #         if word2[:i] + word2[i + 1 :] == word1:
        #             return True
        #     return False

        # n = len(words)
        # dp = [1]*n
        # for i in range(1,n):
        #     for j in range(i):
        #         if isPredecessor(words[j],words[i]):
        #             dp[i]=max(dp[i],1+dp[j])

        # return max(dp)
        #
        #
        store: defaultdict(int) = defaultdict(lambda: 1, {words[0]: 1})
        n = len(words)
        # print(store["xb"])

        for i in range(1, n):
            store[words[i]] = 1
            for k in range(len(words[i])):
                prev = words[i][:k] + words[i][k + 1 :]
                if prev in store:
                    # print(i,k,p)
                    store[words[i]] = max(store[words[i]], 1 + store[prev])

        return max(store.values())


if __name__ == "__main__":
    solution = Solution()
    print(solution.longestStrChain(words=["a", "b", "ba", "bca", "bda", "bdca"]))
