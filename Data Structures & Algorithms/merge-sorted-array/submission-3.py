class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i = 0
        j = 0
        r = len(nums1) - 1
        r1 = m-1
        r2 = n-1
        while r >= 0:
            if r2 < 0:
                nums1[r] = nums1[r1]
                r1 -= 1
            elif r1 < 0 or nums2[r2] >= nums1[r1]:
                nums1[r] = nums2[r2]
                r2 -= 1
            else:
                nums1[r] = nums1[r1]
                r1 -= 1
            r -= 1

        