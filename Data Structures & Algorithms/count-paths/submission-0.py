class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}
        def dfs(i,j):
            # base case here
            if i == m or j == n:
                # outside boundary
                memo[(i,j)] = 0
                return 0

            # this is the case i missed
            if i == m-1 and j == n-1:
                # we hit the end, we found a path
                memo[(i,j)] = 1
                return 1

            if (i,j) in memo:
                return memo[(i,j)]

            memo[(i,j)] = dfs(i+1,j) + dfs(i,j+1)
            return memo[(i,j)]

        return dfs(0,0)