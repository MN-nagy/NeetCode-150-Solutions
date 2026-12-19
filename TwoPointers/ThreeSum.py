class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()

        ans = []
        for i in range(len(nums) - 2):
            if nums[i] > 0: break
            if i > 0 and nums[i] == nums[i - 1]: continue
            l = i + 1
            r = len(nums) - 1
            while l < r:
                while l < r and nums[i] + nums[l] + nums[r] > 0:
                    r -= 1
                while l < r and nums[i] + nums[l] + nums[r] < 0:
                    l += 1
                if l < r and nums[i] + nums[l] + nums[r] == 0:
                    ans.append([nums[l], nums[i], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1

        return ans
