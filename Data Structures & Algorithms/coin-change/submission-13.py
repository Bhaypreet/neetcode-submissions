class Solution:
    def f(self,nums,target,i,dp):
        if target == 0:
            return 0
        if target < 0 or i >= len(nums):
            return float('inf')

        if dp[i][target] != -1:
            return dp[i][target]

        a = self.f(nums,target-nums[i],i,dp)+1
        b = self.f(nums,target,i+1,dp)

        dp[i][target] = min(a,b)
        return dp[i][target]

    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        if min(coins) > amount:
            return -1
        dp = [[-1 for _ in range(10000)] for _ in range(len(coins)+10)]
        a = self.f(coins,amount,0,dp)
        if a == float('inf'):
            return -1
        return a



