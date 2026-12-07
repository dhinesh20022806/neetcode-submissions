import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        

        res = float("inf")

        for k in range(1, max(piles) + 1):
            hour = 0

            for j in range(len(piles)):
                hour += math.ceil(piles[j]/k)
                
            if res > k and hour <= h:
                res = k
                break

        return res