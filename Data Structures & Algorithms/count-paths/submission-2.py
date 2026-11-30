class Solution:
    def f(self,i,j,m,n,dp):
        if i > m or j > n :
            return 0
        if i == m and j == n :
            return 1

        if dp[i][j] != -1:
            return dp[i][j]

        a = self.f(i+1,j,m,n,dp)
        b = self.f(i,j+1,m,n,dp) 
        dp[i][j] = a+b

        return dp[i][j]

    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[-1 for _ in range(n)] for _ in range(m)]
        return self.f(0,0,m-1,n-1,dp)