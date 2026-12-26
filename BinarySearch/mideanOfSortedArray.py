class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]):
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        tl = m + n
        l, r = 0, m
        while l <= r:
            mid = l + (r - l) // 2
            x = mid
            y = (tl + 1) // 2 - x
            left1 = nums1[x - 1] if x > 0 else float("-inf")
            right1 = nums1[x] if x < m else float("inf")

            left2 = nums2[y - 1] if y > 0 else float("-inf")
            right2 = nums2[y] if y < n else float("inf")

            if left1 <= right2 and left2 <= right1:
                if tl % 2 == 0:
                    return (max(left1, left2) + min(right1, right2)) / 2
                else:
                    return max(left1, left2)
            elif left1 > right2:
                r = mid - 1
            else:
                l = mid + 1
