class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        nums.sort()
        
        res = 0

        for i in range(len(nums)):
            diff = 1
            for j in range(i + 1, len(nums)):

                if nums[j] - nums[i] == diff:

                    res = max(res, diff + 1)
                    diff += 1
        
        return res