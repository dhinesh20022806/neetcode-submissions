class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        res = 0

        left = 0
        right = 0
        element = set()

        while right < len(s):

            if s[right] in element:
                while s[right] in element:

                    element.remove(s[left])
                    left += 1
            
            element.add(s[right])
            res = max(res, (right - left) + 1)
            right += 1

        return res

        