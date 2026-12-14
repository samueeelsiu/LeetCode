class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0

        dp = [[0] * n for _ in range(m)]
        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j] == 1:
                    if i + 1 < m and j > 0 and j + 1 < n:
                        dp[i][j] = 1 + min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1])
                    else:
                        dp[i][j] = 1
                    ans += dp[i][j] - 1

        dp = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    if i > 0 and j > 0 and j + 1 < n:
                        dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i - 1][j], dp[i - 1][j + 1])
                    else:
                        dp[i][j] = 1
                    ans += dp[i][j] - 1

        return ans