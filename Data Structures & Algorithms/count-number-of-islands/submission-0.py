class Solution:

    def dfs (self, grid: List[List[str]], i: int, j:int, h:int, w:int)->None:
        if(grid[i][j]=="0"):
            return
        grid[i][j]= "0"

        if(i>0):
            self.dfs(grid, i-1, j, h, w)
        
        if(j>0):
            self.dfs(grid, i, j-1, h, w)

        if(i<(h-1)):
            self.dfs(grid, i+1, j, h, w)
        if(j<(w-1)):
            self.dfs(grid, i, j+1, h, w)

        



    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0

        h = len(grid)
        w = len(grid[0])

        for i in range(h):
            for j in range(w):
                if grid[i][j]=="1":
                    count += 1
                    self.dfs(grid, i, j, h, w)
        return count


    

