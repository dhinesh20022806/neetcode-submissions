class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if s1 == s2:
            return True
        
        def permute(strs):

            if not strs:
                return [[""]]

            if len(strs) == 1:
                return [[strs]]
            
            res = permute(strs[1:])

            result = []
            for i in res:
                for j in range(0, len(i) + 1):
                    p_copy = i.copy()
                    p_copy.insert(j, strs[0])
                    result.append(p_copy)
            
            return result
        
        left = 0
        right = len(s1)

        while right <= len(s2):
            res = permute(s2[left:right])

            for strs in res:
                if "".join(strs) == s1:
                    return True
            left += 1
            right += 1
        return False


