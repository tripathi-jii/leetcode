class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        p = [0] * (n + 1)
        q = [0] * (n + 1)

        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            q[i + 1] = q[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        total = q[n]

        for i in range(1, n + 1):
            for j in range(i):
                val = dp[j] + p[i] * (q[i] - q[j])

                if i < n:
                    val += k * (total - q[i])

                dp[i] = min(dp[i], val)

        return dp[n] + k * total