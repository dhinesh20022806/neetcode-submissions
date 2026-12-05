class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        
        # if len(blocks) < k:
        #     return -1
        
        res = float("inf")
        l = 0
        count = {}
        for r in range(len(blocks)):

            if blocks[r] == "B":
                count["B"] = 1 + count.get("B", 0)
            

            if (r - l + 1) == k:

                res = min(res, (r -l + 1) - count.get("B", 0))

                if blocks[l] == 'B':
                    count["B"] -= 1
                
                l += 1
        
        return res