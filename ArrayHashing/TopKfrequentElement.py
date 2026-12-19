from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)
        sorted_count = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))
        return list(sorted_count.keys())[:k]
