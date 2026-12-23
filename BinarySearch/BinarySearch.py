class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums) -1

        while l <= r:
            m = l + (r - l) // 2

            if nums[m] == target:
                return m
            elif nums[m] < target:
                l = m + 1
            else:
                r = m - 1

        return -1

# lower bond
# class Solution:
#     def search(self, nums: list[int], t: int) -> int:
#         l, r = 0, len(nums)
#         while l < r:
#             m = l + (r - l) // 2
#             if nums[m] < t:
#                 l = m + 1
#             else:
#                 r = m
#
#         return l
#
#
# # upper bond
# class Solution:
#     def search(self, nums: list[int], t: int) -> int:
#         l, r = 0, len(nums)
#         while l < r:
#             m = l + (r - l) // 2
#             if nums[m] <= t:
#                 l = m + 1
#             else:
#                 r = m
#
#         return l
#
