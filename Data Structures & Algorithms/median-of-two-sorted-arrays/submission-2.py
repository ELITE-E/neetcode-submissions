class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # merged = nums1 + nums2
        # sortedArr =sorted(merged)
        sortedArr = sorted(nums1 + nums2)
        
        def median(arr):
            n = len(arr)
            mid = n // 2

            if n % 2 == 1:
                return arr[mid]
            else :
                return (arr[mid-1]+arr[mid]) / 2
        
        soln = median(sortedArr)
        return soln
