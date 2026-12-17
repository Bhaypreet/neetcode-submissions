class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        lis = {0:1}

        pref = 0
        ans = 0
        for i in range(len(nums)):
            pref+=nums[i]
            a = pref-k
            if a in lis:
                ans+=lis[a]
            if pref in lis:
                lis[pref] +=1
            else:
                lis[pref] = 1
        return ans