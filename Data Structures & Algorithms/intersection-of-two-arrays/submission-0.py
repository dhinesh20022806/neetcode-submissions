class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:

        nums1.sort()
        nums2.sort()
        
        res = []
        for i in range(len(nums1)):

            if i > 0 and nums1[i - 1] == nums1[i]:
                continue

            for j in range(len(nums2)):

                if j > 0 and nums2[j - 1] == nums2[j]:
                    continue

                if nums1[i] == nums2[j]:
                    res.append(nums2[j])
        return res
