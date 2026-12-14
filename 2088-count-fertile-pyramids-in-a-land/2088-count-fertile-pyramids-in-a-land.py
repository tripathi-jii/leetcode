class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0

        def count(g):
            dp = [[0] * n for _ in range(m)]
            res = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if g[i][j] == 1:
                        if i == m - 1 or j == 0 or j == n - 1:
                            dp[i][j] = 1
                        else:
                            dp[i][j] = min(
                                dp[i + 1][j - 1],
                                dp[i + 1][j],
                                dp[i + 1][j + 1]
                            ) + 1

                        res += dp[i][j] - 1

            return res

        ans += count(grid)
        ans += count(grid[::-1])

        return ans