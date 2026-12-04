class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        characters = {}

        for c in s:
            characters[c] = 1 + characters.get(c, 0)
        
        l = 0
        r = 0
        res = 0
        while r < len(s):

            high = 0
            for j in range(l, r):
                high = max(characters[s[j]], high)

            if (((r - l) + 1) - high) <= k:
               res = max(res, (r -l) + 1)
            else:
                l += 1
            
            r += 1
        return res

        

