class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        t = len(s1)
        n = len(s2)

        if n < t:
            return False

        alpha1 = [0] * 26
        alpha2 = [0] * 26

        for i in s1:
            alpha1[ord(i) - ord("a")] += 1

        for i in range(t):
            alpha2[ord(s2[i]) - ord("a")] += 1

        if alpha1 == alpha2:
            return True

        for r in range(t, n):
            outgoing = ord(s2[r - t]) - ord("a")
            incoming = ord(s2[r]) - ord("a")

            alpha2[outgoing] -= 1
            alpha2[incoming] += 1

            if alpha1 == alpha2:
                return True

        return False
