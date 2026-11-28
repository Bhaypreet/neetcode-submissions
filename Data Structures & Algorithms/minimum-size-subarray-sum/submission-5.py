class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        ans = 100000
        for i in range(len(nums)):
            l = i
            s = nums[l]
            while(l < len(nums)-1):
                if s >= target:
                    ans = min(ans,l-i+1)
                    break
                else:
                    l+=1
                    s+=nums[l]
            
            if s >= target:
                ans = min(ans,l-i+1)
        return ans if ans != 100000 else 0
