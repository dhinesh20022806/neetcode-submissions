import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        res = float("inf")

        L,R = 1, max(piles)

        while L <= R:

            k = (L + R) // 2

            hour = 0

            for pile in piles:
                hour += math.ceil(pile/k)
            
            if hour <= h:
                res = min(res, k)
                R = k - 1
            else:
                L = k + 1
        
        return res
        