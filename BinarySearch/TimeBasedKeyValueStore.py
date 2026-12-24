class TimeMap:
    def __init__(self):
        self.hash_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hash_map.setdefault(key, []).append((timestamp, value))


    def get(self, key: str, timestamp: int) -> str:
        curr_val = self.hash_map.get(key, [])
        if not curr_val: return ""
        l, r = 0, len(curr_val)
        while l < r:
            m = l + (r - l) // 2
            if curr_val[m][0] <= timestamp:
                l = m + 1
            else:
                r = m

        if l == 0: return ""
        return curr_val[l - 1][1]
