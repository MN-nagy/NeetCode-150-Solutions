from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = defaultdict(list)
        for l in strs:
            d["".join(sorted(l))].append(l)
        return list(d.values())
