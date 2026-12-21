class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) == 0:
            return ""

        longest = s[0]

        def expandString(startIdx, endIdx):
            nonlocal longest
            if startIdx < 0 or endIdx >= len(s):
                return

            if s[startIdx] == s[endIdx]:
                currStr = s[startIdx:endIdx + 1]
                if len(currStr) > len(longest):
                    longest = currStr

                expandString(startIdx - 1, endIdx + 1)


        for i in range(0, len(s)):
            expandString(i-1, i+1)
            expandString(i, i+1)

        return longest