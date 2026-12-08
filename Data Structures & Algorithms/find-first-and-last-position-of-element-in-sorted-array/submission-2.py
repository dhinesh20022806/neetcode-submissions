class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:

        if not nums:
            return [-1, -1]
        
        return [self.lowerBound(nums, target), self.upperBound(nums, target)]
    
    def upperBound(self, nums, target):

        L,R = 0, len(nums) -1

        while L < R:

            m = math.ceil((L + R) / 2)
            if nums[m] == target:
                L = m
            elif nums[m] > target:
                R = m - 1
            else:
                L = m + 1
        
        return R if nums[R] == target else -1
    

    def lowerBound(self, nums, target):

        L,R = 0, len(nums) - 1

        while L < R:

            m = (L + R) // 2

            if nums[m] == target:
                R = m
            elif nums[m] < target:
                L  = m + 1
            else:
                R = m - 1
        
        return L if nums[L] == target else -1
