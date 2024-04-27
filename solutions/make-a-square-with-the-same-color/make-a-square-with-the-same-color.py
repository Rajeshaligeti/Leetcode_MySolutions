class Solution:
    def canMakeSquare(self, grid: List[List[str]]) -> bool:
        for i in range(2):
            for j in range(2):
                if grid[i][j] == grid[i][j+1] == grid[i+1][j] == grid[i+1][j+1]:
                    return True
        for i in range(3):
            for j in range(3):
                original_color = grid[i][j]
                grid[i][j] = 'B' if original_color == 'W' else 'W'
                for x in range(2):
                    for y in range(2):
                        if grid[x][y] == grid[x][y+1] == grid[x+1][y] == grid[x+1][y+1]:
                            return True
                grid[i][j] = original_color
        return False
