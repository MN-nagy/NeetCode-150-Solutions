class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        ans = 0
        for i, v in enumerate(heights):
            j = i
            k = i
            while j + 1 < n and v <= heights[j + 1]:
                j+=1
            while k  > 0 and v <= heights[k - 1]:
                k-=1

            ans = max(ans, (j - k + 1) * v)

        return ans



# stack solution O(n)
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        s = []
        ans = 0
        for i, v in enumerate(heights + [0]):
            while s and v < heights[s[-1]]:
                h_idx = s.pop()
                curr_h = heights[h_idx]
                l = s[-1] if s else -1
                ans = max(ans, (i - l - 1) * curr_h)

            s.append(i)

        return ans
