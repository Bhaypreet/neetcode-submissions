class Solution:
    def f(self,nums,target,lis,ans,i):
        if target == 0 :
            if lis not in ans:
                ans.append(lis[:])
            return lis
        if target < 0 or i == len(nums):
            return lis

        lis.append(nums[i])
        self.f(nums,target-nums[i],lis,ans,i+1)
        
        lis.pop()
        while i + 1 < len(nums) and nums[i] == nums[i + 1]:
            i += 1

        self.f(nums,target,lis,ans,i+1)

        return ans

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        return self.f(candidates,target,[],[],0)