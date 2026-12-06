class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = [] # [r, c, time]
        ROWS, COLS = len(grid), len(grid[0])
        curr_time = 0
        num_fresh_fruits = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    num_fresh_fruits += 1
                elif grid[i][j] == 2:
                    queue.append([i-1, j, 1])
                    queue.append([i+1, j, 1])
                    queue.append([i, j-1, 1])
                    queue.append([i, j+1, 1])

        while(queue):
            r, c, time = queue.pop(0)
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 2 or grid[r][c] == 0:
                continue
            
            curr_time = max(curr_time, time)

            grid[r][c] = 2
            num_fresh_fruits -= 1
            
            queue.append([r-1, c, time+1])
            queue.append([r+1, c, time+1])
            queue.append([r, c-1, time+1])
            queue.append([r, c+1, time+1])
    
        if num_fresh_fruits > 0:
            return -1
        
        return curr_time

        