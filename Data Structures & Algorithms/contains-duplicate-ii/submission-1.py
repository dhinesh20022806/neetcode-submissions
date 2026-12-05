class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        if k == 0:
            return False
        
        hashMap = {}

        for i in range(len(nums)):

            if nums[i] in hashMap:

                if not abs(hashMap[nums[i]] - i) <= k:
                    return False
            
            if not nums[i] in hashMap:
                hashMap[nums[i]] = i
            
        return True