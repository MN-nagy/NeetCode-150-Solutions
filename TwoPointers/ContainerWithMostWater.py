class Solution:
    def maxArea(self, heights: list[int]) -> int:

        ans = 0
        l = 0
        r = len(heights) - 1

        while l < r:
            area = (r - l) * min(heights[r], heights[l])
            ans = max(ans, area)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return ans
