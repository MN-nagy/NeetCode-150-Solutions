# we need string t in s
class Solution1:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""


        ns = [0] * 128
        ts = [0] * 128

        for i in t:
            ts[ord(i)] += 1

        min_len = len(s) + 1
        min_l = 0
        min_r = 0

        l = 0
        for r in range(len(s)):
            ns[ord(s[r])] += 1
            while all(ns[i] >= ts[i] for i in range(128)):
                if r - l + 1 > min_len:
                    min_len = r - l + 1
                    min_l = l
                    min_r = r

                ns[ord(s[l])] -= 1
                l += 1

        if min_len == len(s) + 1: return ""
        return s[min_l:min_r + 1]



# we need string t in s
class Solution2:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""


        ns = [0] * 128
        ts = [0] * 128

        for i in t:
            ts[ord(i)] += 1

        min_len = len(s) + 1
        min_l = 0
        min_r = 0

        l = r = 0
        while r < len(s):
            while r < len(s) and not all(ns[i] >= ts[i] for i in range(128)):
                ns[ord(s[r])] += 1
                r += 1

            while all(ns[i] >= ts[i] for i in range(128)):
                if r - l < min_len:
                    min_len = r - l
                    min_l = l
                    min_r = r


                ns[ord(s[l])] -= 1
                l += 1


        if min_len == len(s) + 1: return ""
        return s[min_l:min_r]



class Solution3:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""

        ns = [0] * 128
        ts = [0] * 128

        have = 0
        need = 0

        for i in t:
            idx = ord(i)

            if ts[idx] == 0:
                need += 1

            ts[idx] += 1


        min_len = len(s) + 1
        min_l = 0

        l = 0
        for r in range(len(s)):
            idx = ord(s[r])

            ns[idx] += 1

            if ns[idx] == ts[idx]:
                have += 1

            while have == need:
                if r - l + 1 < min_len:
                    min_len = r - l + 1
                    min_l = l

                idx = ord(s[l])
                if ns[idx] == ts[idx]:
                    have -= 1

                ns[idx] -= 1
                l += 1

        if min_len == len(s) + 1: return ""
        return s[min_l:min_l+min_len]
