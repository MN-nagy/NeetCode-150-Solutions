class Solution:
    def encode(self, strs: list[str]) -> str:
        res = ""
        delemeter = "#"
        for s in strs:
            res += str(len(s)) + delemeter + s
        return res

    def decode(self, s: str) -> list[str]:
        res = []
        delemeter = "#"
        i = 0
        while i < len(s):
            j = s.find(delemeter, i)
            len_str = s[i:j]
            len_word = int(len_str)
            word_start = j + 1
            word_end = word_start + len_word
            res.append(s[word_start:word_end])
            i = word_end
        return res
