class Solution:
    def f(self,i,nums,lis,ans):
        if i == len(nums):
            ans.append(lis[:])
            return ans
        lis.append(nums[i])
        self.f(i+1,nums,lis,ans)
        lis.pop()
        self.f(i+1,nums,lis,ans)

        return ans

    def subsets(self, nums: List[int]) -> List[List[int]]:
        return self.f(0,nums,[],[])