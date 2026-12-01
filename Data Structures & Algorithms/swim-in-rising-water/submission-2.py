class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        visited = set()
        ROWS = len(grid)
        COLS = len(grid)
        h = []
        heapq.heappush(h, [grid[0][0], 0,0])
        visited.add(grid[0][0])
        dirs = [(-1,0),(1,0),(0,1),(0,-1)]
        max_so_far = grid[0][0]
	

        while h:
            t, r, c = heapq.heappop(h)
            max_so_far = max(max_so_far, t)
            
            if r == ROWS-1 and c == COLS-1:
                return max_so_far
            
            for dr, dc in dirs:
                nr = r + dr
                nc = c + dc
                
                if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS or (nr,nc) in visited:
                    continue
                
                visited.add((nr,nc))
                
                heapq.heappush(h, [grid[nr][nc], nr, nc])
