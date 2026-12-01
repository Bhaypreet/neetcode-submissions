class Solution:
    def f(self,grid,i,j,dp):
        
        a=b=c=d=0

        if dp[i][j] != -1:
            return dp[i][j]

        if i+1 < len(grid) and grid[i+1][j] > grid[i][j]:
            a = self.f(grid,i+1,j,dp)+1
        if j+1 < len(grid[0]) and grid[i][j+1] > grid[i][j]:
            b = self.f(grid,i,j+1,dp)+1
        if i-1 >= 0 and grid[i-1][j] > grid[i][j]:
            c = self.f(grid,i-1,j,dp)+1
        if j-1 >= 0 and grid[i][j-1] > grid[i][j]:
            d = self.f(grid,i,j-1,dp)+1
        
        dp[i][j] = max(a,b,c,d)

        return dp[i][j]
        
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:

        dp = [[-1 for _ in range(len(matrix[0]))] for _ in range(len(matrix))]

        maxi = 0
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                maxi = max(maxi,self.f(matrix,i,j,dp))

        return maxi+1