class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        t = len(s2)

        if n > t: return False

        ns = [0] * 26
        ts = [0] * 26

        for i in s1:
            ns[ord(i) - ord('a')] += 1


        l = 0
        r = n
        for i in range(l, r):
            ts[ord(s2[i]) - ord('a')] += 1


        if ns == ts: return True

        while r < t:
            ts[ord(s2[l]) - ord('a')] -= 1
            ts[ord(s2[r]) - ord('a')] += 1
            l += 1
            r += 1
            if ns == ts: return True

        return False
