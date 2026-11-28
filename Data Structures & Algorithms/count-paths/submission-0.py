class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        rows = m
        cols = n

        dp = [[0]*cols for _ in range(rows)]

        for i in range(cols):
            dp[0][i] = 1

        for i in range(rows):
            dp[i][0] = 1

        for i in range(1,rows):
            for j in range(1,cols):
                dp[i][j] = dp[i-1][j] + dp[i][j-1]

        print(dp)

        return dp[rows-1][cols-1]