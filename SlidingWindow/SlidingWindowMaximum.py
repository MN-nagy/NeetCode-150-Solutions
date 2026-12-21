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



from collections import deque


class Solution1:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        if len(nums) == k: return [max(nums)]

        q = deque()
        ans = []


        for r in range(len(nums)):
            while q and nums[q[-1]] <= nums[r]:
                q.pop()

            q.append(r)

            if q[0] <= r - k:
                q.popleft()

            if r >= k - 1:
                ans.append(nums[q[0]])

        return ans
