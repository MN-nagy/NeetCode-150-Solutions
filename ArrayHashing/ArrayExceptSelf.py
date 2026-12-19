class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        ans = []
        n = len(nums)

        # total left
        ll = 1
        for l in range(n):
            ll *= nums[l - 1] if l > 0 else 1
            ans.append(ll)


        # total right
        rr = 1
        for r in range(n - 2, -1, -1):
            rr *= nums[r + 1]
            ans[r] *= rr

        return ans
