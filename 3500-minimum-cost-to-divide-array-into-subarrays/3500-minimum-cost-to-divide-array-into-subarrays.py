class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefix_nums = list(accumulate(nums, initial=0))
        prefix_cost = list(accumulate(cost, initial=0))

        dp = [float("inf")] * n + [0]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                cur = (
                    prefix_nums[j + 1] * (prefix_cost[j + 1] - prefix_cost[i])
                    + k * (prefix_cost[n] - prefix_cost[i])
                    + dp[j + 1]
                )
                if cur < dp[i]:
                    dp[i] = cur

        return int(dp[0])