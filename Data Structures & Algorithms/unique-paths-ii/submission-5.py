class Solution:
    def f(self,grid,i,j,m,n,dp):
        if i == m and j == n :
            return 1
        if i > m or j > n :
            return 0
            
        if dp[i][j] != -1:
            return dp[i][j]
        
        if grid[i][j] ==1 :
            return 0

        right = self.f(grid,i,j+1,m,n,dp)
        down = self.f(grid,i+1,j,m,n,dp)
        dp[i][j] = right+down

        return dp[i][j]
        
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        if obstacleGrid[0][0] == 1 or obstacleGrid[m-1][n-1] == 1:
            return 0
        dp = [[-1 for _ in range(n)] for _ in range(m)]

        return self.f(obstacleGrid,0,0,m-1,n-1,dp)