class Solution:
    def f(self,grid,i,j,dp):
        if i == len(grid)-1 and j == len(grid[0])-1:
            return grid[i][j]
        
        if i > len(grid)-1 or j < 0 or j > len(grid[0])-1 :
            return float("inf")

        if dp[i][j] != -1:
            return dp[i][j]
        
        a = self.f(grid,i+1,j,dp)+grid[i][j]
        b = self.f(grid,i,j+1,dp)+grid[i][j]
        dp[i][j] = min(a,b)

        return dp[i][j]

    def minPathSum(self, grid: List[List[int]]) -> int:
        dp = [[-1 for _ in range(len(grid[0]))] for _ in range(len(grid))]
        return self.f(grid,0,0,dp)