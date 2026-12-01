class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        k = m + n - 1
        x = m -1
        i = n -1

        while i >= 0: 
            if x >= 0 and nums1[x] > nums2[i]:
                nums1[k] = nums1[x]
                k -= 1
                x -= 1
            else:
                nums1[k] = nums2[i]
                k -= 1
                i -= 1

        