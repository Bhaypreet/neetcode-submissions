class Solution:
    def f(self,n,dp):
        if n == 0:
            return 1
        if n < 0 :
            return 0

        if dp[n] != -1:
            return dp[n]

        a = self.f(n-1,dp)
        b = self.f(n-2,dp)
        dp[n] = a+b

        return dp[n]


    def climbStairs(self, n: int) -> int:
        dp = [-1 for _ in range(n+1)]
        return self.f(n,dp)