class Solution:
    def f(self,s,t,i,j,dp):
        if j >= len(t):
            return 1
        if i >= len(s):
            return 0

        if dp[i][j] != -1:
            return dp[i][j]

        if s[i] != t[j]:
            dp[i][j] = self.f(s,t,i+1,j,dp)
        else:
            take = self.f(s,t,i+1,j,dp)
            nottake = self.f(s,t,i+1,j+1,dp)
            dp[i][j] = take+nottake

        return dp[i][j]

    def numDistinct(self, s: str, t: str) -> int:
        target = t.split()
        dp = [[-1 for _ in range(len(s))] for _ in range(len(s))]
        return self.f(s,t,0,0,dp)