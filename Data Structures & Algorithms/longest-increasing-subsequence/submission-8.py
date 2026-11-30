class Solution:
    def f(self,nums,i,pre,dp):
        if i >= len(nums):
            return 0
        
        if dp[i][pre] != -1:
            return dp[i][pre]

        if nums[i] <= pre :
            dp[i][pre] = self.f(nums,i+1,pre,dp)
            return dp[i][pre]
        elif nums[i] > pre :
            a = self.f(nums,i+1,nums[i],dp)+1
            b = self.f(nums,i+1,pre,dp)
            dp[i][pre] = max(a,b)
            return dp[i][pre]
            

    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [[-1 for _ in range(2001)] for _ in range(len(nums)+1)]
        return self.f(nums,0,-1001,dp)
        