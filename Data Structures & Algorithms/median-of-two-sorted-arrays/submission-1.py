class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # `nums1` should be the smaller array always
        if len(nums1) > len(nums2): 
            nums1, nums2 = nums2, nums1
        half = (len(nums1) + len(nums2) + 1) // 2

        # We take `n` elements from `nums1` for the left split
        # Binary search on how many elements we take from `nums1`
        l = 0
        r = len(nums1)
        while l <= r: 
            n = (l + r) // 2
            m = half - n
            left1 = nums1[n-1] if n > 0 else float('-inf')
            right1 = nums1[n] if n < len(nums1) else float('inf')
            left2 = nums2[m-1] if m > 0 else float('-inf')
            right2 = nums2[m] if m < len(nums2) else float('inf')
            if left1 > right2:
                r = n - 1
            elif left2 > right1:
                l = n + 1
            else:
                break
        if (len(nums1) + len(nums2)) % 2 == 1:
            return max(left1, left2)
        return (max(left1, left2) + min(right1, right2)) / 2