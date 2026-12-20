class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:

        ans = []
        l = 0
        r = k
        while r <= len(nums):
            ans.append(max(nums[l:r]))
            l += 1
            r += 1

        return ans



class Solution1:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        return [0]



