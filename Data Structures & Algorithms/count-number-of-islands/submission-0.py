class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        num_islands = 0
        ROWS, COLS = len(grid), len(grid[0])
        found_map = [['0'] * COLS for _ in range(ROWS)]

        def increment(found_map, current_location):
            r, c = current_location

            if r<0 or c<0 or r>=ROWS or c>=COLS or found_map[r][c] == '1' or grid[r][c] == '0':
                return

            found_map[r][c] = '1'

            # Up
            increment(found_map, [r-1, c])

            # Down
            increment(found_map, [r+1, c])

            # Left
            increment(found_map, [r, c-1])

            # Right
            increment(found_map, [r, c+1])

        for i in range(ROWS):
            for j in range(COLS):
                print(grid[i][j], " ", found_map[i][j])
                if grid[i][j] == '1' and found_map[i][j] == '0':
                    print("here")
                    num_islands+=1
                    increment(found_map, [i,j])

        return num_islands

