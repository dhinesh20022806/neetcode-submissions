class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:


        
        hashMap = {}

        for r in range(len(nums)):

            if nums[r] in hashMap:

                if abs(hashMap[nums[r]] - r) <= k:
                    return True
            
            
            hashMap[nums[r]] = r
            
     

        return False