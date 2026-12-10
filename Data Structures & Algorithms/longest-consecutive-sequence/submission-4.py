class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if not nums:
            return 0
        

        hashMap = {}

        for i in range(len(nums)):
            hashMap[nums[i]] = True
        
        res = 0

        for num in nums:

            key = num
            count = 0
            while key in hashMap:
                key += 1
                count += 1
            
            res = max(res, count)
        
        return res
            
