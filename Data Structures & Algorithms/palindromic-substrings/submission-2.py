class Solution:
    def countSubstrings(self, s: str) -> int:
        substringCount = 0

        def expandString(startIdx, endIdx):
            nonlocal substringCount

            if startIdx < 0 or endIdx >= len(s):
                return
            
            if s[startIdx] == s[endIdx]:
                substringCount += 1
                expandString(startIdx - 1, endIdx + 1)

        for i in range(0, len(s)):
            substringCount += 1
            expandString(i-1, i+1)
            expandString(i, i+1)

        return substringCount