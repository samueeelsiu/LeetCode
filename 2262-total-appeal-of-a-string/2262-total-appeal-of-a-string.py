class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = {}
        ans = 0
        for i, c in enumerate(s):
            prev = last.get(c, -1)
            ans += (i - prev) * (n - i)
            last[c] = i
        return ans