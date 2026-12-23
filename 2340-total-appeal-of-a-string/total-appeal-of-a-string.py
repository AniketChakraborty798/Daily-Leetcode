class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        cur = total = 0

        for i, c in enumerate(s):
            cur += i - last.get(c, -1)
            total += cur
            last[c] = i

        return total