class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        if not nums:
            return []

        max_heap = []

        for i in range(k):
            
            max_heap.append(-nums[i])
        
        heapq.heapify(max_heap)

        res = []
        res.append(-max_heap[0])
       
        for i in range(k, len(nums)):

            heapq.heappush(max_heap, -nums[i])
            res.append(-max_heap[0])
        
        return res