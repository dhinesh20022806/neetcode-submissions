class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        
        res = 0

        l = 0

        for r in range(len(customers)):

            if (r - l + 1) == minutes:

                total = 0

                for i in range(l, r + 1):
                    total += customers[i]
                
                for i in range(len(customers)):

                    if i >= l and i <= r:
                        continue
                    if grumpy[i] == 0:
                        total += customers[i]
                 
                
                res = max(res, total)

                l += 1
        
        return res