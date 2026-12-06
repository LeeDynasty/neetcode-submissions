class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        ROWS, COLS = len(grid), len(grid[0])
        found_map = [[0] * COLS for _ in range(ROWS)]

        def findIslandArea(current_location):
            r, c = current_location

            if r < 0 or c < 0 or r == ROWS or c == COLS or grid[r][c] == 0 or found_map[r][c] == 1:
                return 0

            found_map[r][c] = 1

            # Up
            up_area = findIslandArea([r-1, c])

            # Down
            down_area = findIslandArea([r+1, c])
            
            # Left
            left_area = findIslandArea([r, c-1])

            # Right
            right_area = findIslandArea([r, c+1])

            return 1 + up_area + down_area + left_area + right_area
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1 and found_map[i][j] == 0:
                    curr_island_area = findIslandArea([i, j])
                    max_area = max(curr_island_area, max_area)

        return max_area
