class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        
        ROWS = len(matrix) 
        COLS = len(matrix[0])
        dp = [[0] * (COLS+1) for _ in range(ROWS+1)]

        max_length = 0
        for r in range(ROWS-1, -1, -1):
            for c in range(COLS - 1, -1, -1):
                if matrix[r][c] == '1':
                    dp[r][c] = 1 + min(dp[r+1][c],dp[r][c+1],dp[r+1][c+1])
                # else it stays 0
                    max_length = max(max_length, dp[r][c])


        return max_length**2
