class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        dp = [[0] * (n+1) for _ in range(m+1)]

        for j in range(n+1):
            dp[m][j] = float('inf')

        for i in range(m+1):
            dp[i][n] = float('inf')

        # we set one of the cells below the starting point to be 0, so we pick the grid value
        dp[m][n-1] = 0

        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
                dp[i][j] = grid[i][j] + min(dp[i+1][j], dp[i][j+1])

        return dp[0][0]
