class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            cur = dp[mask]
            if cur < 0:
                continue
            pos = mask.bit_count() + 1
            for i in range(n):
                if (mask >> i) & 1:
                    continue
                if (mask & prereq[i]) == prereq[i]:
                    nxt = mask | (1 << i)
                    val = cur + score[i] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val

        return dp[size - 1]