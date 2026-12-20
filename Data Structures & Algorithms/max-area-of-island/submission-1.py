class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        def dfs(i, j) -> int:
            if(i<0 or j<0 or i>=h or j>=w):
                return 0
            if(grid[i][j]==0):
                return 0

            grid[i][j] = 0

            return 1+ dfs(i-1, j) + dfs(i, j-1) + dfs(i+1, j) + dfs(i, j+1)
            


        h = len(grid)
        w = len(grid[0])

        max_area = 0

        for i in range(h):
            for j in range (w):
                if(grid[i][j]==1):
                    a = dfs(i,j)
                    if(a>max_area):
                        max_area =a
        return max_area

            
