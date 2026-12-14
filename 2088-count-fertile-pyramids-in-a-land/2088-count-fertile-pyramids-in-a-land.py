class Solution(object):
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        def count(g):
            dp = [row[:] for row in g]
            ans = 0
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1 and dp[r + 1][c] > 0:
                        dp[r][c] = 1 + min(dp[r + 1][c - 1], dp[r + 1][c + 1])
                        ans += dp[r][c] - 1
            return ans

        return count(grid) + count(grid[::-1])