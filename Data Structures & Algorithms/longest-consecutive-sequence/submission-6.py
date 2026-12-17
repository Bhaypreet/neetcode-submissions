class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0 :
            return 0
        maxi = 0
        ans = 1
        nums.sort()
        
        for i in range(1,len(nums)):
            if nums[i] == nums[i-1]+1 :
                ans+=1
            elif nums[i] == nums[i-1]:
                continue
            else:
                maxi = max(maxi,ans)
                ans = 1

        maxi = max(maxi,ans)

        return maxi