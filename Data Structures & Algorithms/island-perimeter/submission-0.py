class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        perimeter = 0
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        four = 4
        ROWS, COLS = len(grid), len(grid[0])

        for i in range(ROWS):
            for j in range(COLS):
                connected = 0
                if grid[i][j] == 1:
                    for dr, dc in directions:
                        if 0 <= i + dr < ROWS and 0 <= j + dc < COLS:
                            if grid[i + dr][j + dc] == 1:
                                connected += 1
                    perimeter += (four - connected)

        return perimeter