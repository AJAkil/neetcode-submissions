class Solution:
    def shortestPath(self, grid: List[List[int]], k: int) -> int:

        ROWS = len(grid)
        COLS = len(grid[0])
        
        if k >= ROWS+COLS-2:
            return ROWS+COLS-2

        Q = deque() # the node/state is (r,c,k_obstacles_used_so_far)
        dirs = [(-1,0),(1,0),(0,1),(0,-1)]
        visited = set() # same here

        Q.append((0,0,0))
        visited.add((0,0,0))
        steps = 0

        while Q:
            n = len(Q)
            for _ in range(n):
                r,c, stops_used = Q.popleft()

                if (r == ROWS-1) and (c == COLS-1):
                    return steps

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                
                    if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS :
                        continue

                    new_used = stops_used + (1 if grid[nr][nc] == 1 else 0) # we dont change the grid itself, cause what if another path took more/less stops to get to that cell?
                
                    if new_used > k:
                        continue # we still continue, cause say this path was not useful to us, but another route can use stops within k and still reach the bottom, so wecan’t completely stop it here, but this path is blocked we can say.

                    if (nr, nc, new_used) in visited:
                        continue

                        # now if the grid is cotained and k is also valid, we can move on
                    Q.append((nr,nc,new_used))
                    visited.add((nr,nc,new_used))
                
            steps += 1


        return -1
