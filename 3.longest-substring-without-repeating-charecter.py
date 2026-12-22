class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_map,left,maxLen = {},0,0

        for right in range(len(s)):
            char = s[right]
            if char in char_map and char_map[char] >= left:
                left = char_map[char]+1
            char_map[char]=right
            maxLen = max(maxLen,right-left+1)

        return maxLen





if __name__ == '__main__':
    solution = Solution()
    print(solution.lengthOfLongestSubstring('abcabcbb'))
