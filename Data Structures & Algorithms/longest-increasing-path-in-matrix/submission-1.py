class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        ROWS = len(matrix)
        COLS = len(matrix[0])
        dirs = [(-1,0), (1,0), (0,-1),(0,1)]

        memo = {}

        def dfs(r,c, prev):
            # base case first
            if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                return 0

            # strictly incrasing
            if matrix[r][c] <= prev:
                return 0


            if (r,c) in memo:
                return memo[(r,c)]



            # the recursive case
            # we need to track the best found so far
        
            best_path = 1 # the cell itself
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                best_path = max(best_path, 1 + dfs(nr, nc, matrix[r][c]))


                # we do it after the loop, when all the paths are considered already
            memo[(r,c)] = best_path
            return best_path
                
			

        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                res = max(res, dfs(r,c, -float('inf')))

        return res
