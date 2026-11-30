class Solution:
    def f(self,nums,i,target,dp):
        if target == 0 :
            return True
        if i >= len(nums):
            return False

        if dp[i][target] != -1:
            return dp[i][target]


        take = self.f(nums,i+1,target-nums[i],dp)
        nottake = self.f(nums,i+1,target,dp)
        dp[i][target] = take or nottake

        return dp[i][target]

    def canPartition(self, nums: List[int]) -> bool:
        a = sum(nums)
        if a%2 != 0 :
            return False

        target = a//2
        dp = [[-1 for _ in range(target+50)] for _ in range(len(nums))]
        return self.f(nums,0,target,dp)
