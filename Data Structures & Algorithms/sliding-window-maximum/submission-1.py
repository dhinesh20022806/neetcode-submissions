class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        queue = []

        queue.append(nums[0])
        for i in range(1, k):

            if queue[-1] < nums[i]:
                queue.append(nums[i])
        

        res = [queue[-1]]

        for j in range(k, len(nums)):

            if queue[-1] < nums[j]:
                queue.append(nums[j])
            
            res.append(queue[-1])
            
        return res
            
        