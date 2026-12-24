class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l , r = 1, max(piles)
        ss = 0

        while l <= r:
            s = l + (r - l) // 2

            k = sum((p + s - 1) // s for p in piles)

            if k <= h:
                r = s - 1
                ss = s
            else:
                l = s + 1


        return ss
