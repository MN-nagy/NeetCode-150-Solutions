class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        decs_p = list(zip(position, speed))
        decs_p.sort(key=lambda decs_p: decs_p[0], reverse=True)
        prev_time = float("-inf")
        fleets = 0
        for c in decs_p:
            t = (target - c[0]) / c[1]
            if t > prev_time:
                fleets += 1
                prev_time = t

        return fleets



## if you really what to solve it with a stack for the problem category


class Solution1:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        decs_p = list(zip(position, speed))
        decs_p.sort(key=lambda decs_p: decs_p[0], reverse=True)
        stack = []
        for c in decs_p:
            t = (target - c[0]) / c[1]
            if not stack or t > stack[-1]:
                stack.append(t)

        return len(stack)

