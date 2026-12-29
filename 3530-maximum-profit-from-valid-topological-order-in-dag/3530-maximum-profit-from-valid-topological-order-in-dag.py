class Solution:
    def maxProfit(self, n, edges, score):
        pre = [0] * n

        for u, v in edges:
            pre[v] |= 1 << u

        N = 1 << n
        dp = [-1] * N
        dp[0] = 0

        for mask in range(N):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1

            for i in range(n):
                if mask & (1 << i):
                    continue

                if (pre[i] & mask) == pre[i]:
                    newmask = mask | (1 << i)
                    dp[newmask] = max(
                        dp[newmask],
                        dp[mask] + score[i] * pos
                    )

        return dp[N - 1]