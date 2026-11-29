class Solution:
    def f(self,nums,target,i,lis,ans):
        if target == 0 :
            ans.append(lis[:])
            return lis
        if target < 0 or i >= len(nums):
            return lis
        
        lis.append(nums[i])
        self.f(nums,target-nums[i],i,lis,ans)
        lis.pop()
        self.f(nums,target,i+1,lis,ans)
        
        return ans




    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        return self.f(nums,target,0,[],[])