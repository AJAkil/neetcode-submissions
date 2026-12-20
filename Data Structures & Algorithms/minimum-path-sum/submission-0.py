class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:

        m = len(grid)
        n = len(grid[0])
        memo = {}

        def dfs(i,j):
            # base case out of bounds:
            if i == m or j == n:
                return float('inf')

            if (i,j) in memo:
                return memo[(i,j)]
            
            # the case where we hit the end
            if i == m-1 and j == n-1:
                memo[(i,j)] = grid[i][j]
                return grid[i][j]

            # recursive case
            memo[(i,j)] = grid[i][j] + min(dfs(i+1,j), dfs(i,j+1))
            return memo[(i,j)]


        return dfs(0,0)

        