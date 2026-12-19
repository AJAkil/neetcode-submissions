class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        memo = {}

        def dfs(r,c):
            if r < 0 or r>=ROWS or c < 0 or c >= COLS:
                return 0 # out of bounds
            
            if (r,c) in memo:
                return memo[(r,c)]

            if matrix[r][c] == '0':
                memo[(r,c)] = 0

            # if its 1, we do this
            down = dfs(r+1,c)
            right = dfs(r,c+1)
            diag = dfs(r+1,c+1)

            if matrix[r][c] == '1':
                memo[(r,c)] = 1 + min(down,right,diag) # why the min here? cause a square of side k must be made of tiny squares of side k-1 overlapping. k-1 squares can be no larger than the minimum or smallest of the 3 side squares. Like, we can only extend that (r,c) square to r or l or diagonal equal to the minimum length of them. Thats how far we can extend this

            return memo[(r,c)]


        dfs(0,0)
        print(memo)
        return max(memo.values())**2


        