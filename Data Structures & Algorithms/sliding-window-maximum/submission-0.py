class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        

        res = []

        for i in range(1 + len(nums) - k):

            high = nums[i]
            print(high)
            stop = i + k

            for j in range(i, len(nums)):
                if stop == j:
                    break
                high = max(high, nums[j])

            res.append(high)
        
        return res