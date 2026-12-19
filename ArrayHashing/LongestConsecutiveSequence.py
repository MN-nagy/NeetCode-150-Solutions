class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        n_set = set(nums)
        max_len = 0

        for num in nums:
            if (num - 1) not in n_set:
                length = 1
                while (num + length) in n_set:
                    length += 1
                max_len = max(length, max_len)

        return  max_len
