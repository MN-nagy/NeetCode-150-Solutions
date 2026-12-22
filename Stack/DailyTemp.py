class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        ans = []
        stack = []
        for i, v in enumerate(temperatures):
            while stack and v > temperatures[stack[-1]]:
                p = stack.pop()
                ans[p] = i - p
            stack.append(i)
            ans.append(0)

        return ans
