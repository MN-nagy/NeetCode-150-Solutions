class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        memo = {}
        for i in range(len(nums)):
            compliment = target - nums[i]
            if compliment in memo:
                return [memo[compliment], i]
            else:
                memo[nums[i]] = i
