class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        l, r = 0, len(matrix)
        while l < r:
            m = l + (r - l) // 2
            if matrix[m][-1] < target:
                l = m + 1
            else:
                r = m

        if l == len(matrix): return False

        r = len(matrix[0]) - 1
        k = 0
        while k <= r:
            m = k + (r - k) // 2
            if matrix[l][m] == target:
                return True
            elif matrix[l][m] < target:
                k = m + 1
            else:
                r = m - 1

        return False


# insain one I found is looping the two at the same time, revise valid soduko


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        r, c = len(matrix), len(matrix[0])
        ll, rr = 0, r * c - 1
        while ll <= rr:
            mid = ll + (rr - ll) // 2
            ri, ci = mid // c, mid % c
            if matrix[ri][ci] == target:
                return True
            elif matrix[ri][ci] < target:
                ll = mid + 1
            else:
                rr = mid - 1

        return False
