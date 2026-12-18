class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        dirs = [(-1,0),(1,0), (0,-1),(0,1)]
        ROWS = len(heights)
        COLS = len(heights[0])

        def dfs(r,c,par_r,par_c, e):
            # boundary and invalid case of base case in recursion
            if r < 0 or r>=ROWS or c < 0 or c >=COLS or ((r,c) in visited):
                return False

            eff = abs(heights[par_r][par_c] - heights[r][c])

            if eff > e:
                return False

            if r == ROWS - 1 and c == COLS - 1:
                return True

            visited.add((r,c))

            res = False

            for dr,dc in dirs:
                row = r + dr
                col = c + dc

                dfs_res = dfs(row,col,r,c, e)

                res = res or dfs_res

            return res


        def feasible(e):
            visited = set()
            visited.add((0,0))
            stack = [(0,0)]
            while stack:
                r,c = stack.pop()
                if r == ROWS-1 and c== COLS-1:
                    return True
                for dr,dc in dirs:
                    row = r + dr
                    col = c + dc
                
                    # validitiy check always here
                    if row < 0 or row >=ROWS or col < 0 or col >= COLS or ((row,col) in visited) or abs(heights[r][c] - heights[row][col]) > e:
                        continue
                
                    # else we are good
                    stack.append((row,col))
                    visited.add((row,col))

            return False



        max_val = -float('inf')
        min_val = float('inf')

        
        for row in range(ROWS):
            max_val = max(max_val, max(heights[row]))
            min_val = min(min_val, min(heights[row]))

        R = max_val - min_val


        L = 0
        res = R
        while L <= R:
            e = (L+R)//2
            if feasible(e):
                res = e
                R = e - 1
            else:
                L = e + 1

        return res
