class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n = len(word)
        ROWS = len(board)
        COLS = len(board[0])
        visited = set()
        dirs = [(-1,0),(1,0),(0,-1),(0,1)]

        def dfs(r,c,i):

            if r >= ROWS or r < 0 or c >= COLS or c < 0 or (r,c) in visited:
                return False

            if i>=n or board[r][c] != word[i]:
                return False # cause if the i-th letter dont match dont continue anymore

            if i == n - 1:
                return True

            # bounds checks
            

           
            
            visited.add((r,c))

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                dfs_res = dfs(nr,nc,i+1)
                if dfs_res:
                    return True
            

            visited.remove((r,c))
            return False # if we didnt get a match while recursing and ended up here


        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0]:
                    res = dfs(r,c,0)
                    if res:
                        return True


        return False
