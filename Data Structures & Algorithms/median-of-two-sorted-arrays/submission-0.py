class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        

        res = nums1 + nums2

        res.sort()

        lastIndex = len(res) - 1

        if lastIndex % 2 == 0:

            return res[lastIndex//2]
        else:

            median = 0

            l = 0
            r = lastIndex

            while l < r:

                median = (res[l] + res[r]) / 2

                l += 1
                r -= 1
            
            return median

