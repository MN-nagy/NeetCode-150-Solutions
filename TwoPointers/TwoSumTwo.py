class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        m = {}
        for i in range(len(numbers)):
            comp = target - numbers[i]
            if comp in m:
                return [m[comp] + 1, i + 1]
            else:
                m[numbers[i]] = i
        return [0, 0]
