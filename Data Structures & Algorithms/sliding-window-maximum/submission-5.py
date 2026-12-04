class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        queue = []

        queue.append(nums[0])
        for i in range(1, k - 1):

            if queue[-1] < nums[i]:
                queue.append(nums[i])
        

        res = []

        for j in range(k - 1, len(nums)):

            if queue[-1] < nums[j]:
                queue.append(nums[j])
            
            res.append(queue[-1])
        return res
            
        