class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        

        l = 0
        r = 0
        character = {}

        res = 0

        while r < len(s):

            if s[r] in character:
                l = max(character[s[r]] + 1, l)
            character[s[r]] = r

            res = max(res, (r - l) + 1)

            r += 1
        
        return res