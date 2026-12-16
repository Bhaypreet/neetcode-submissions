class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = []
        suf = []

        p = 1
        s = 1

        for item in nums:
            p*=item
            pre.append(p)

        for i in range(len(nums)-1,-1,-1):
            s*=nums[i]
            suf.append(s)

        suf = suf[::-1]

        lis = [suf[1]]

        for i in range(1,len(nums)-1):
            ans = pre[i-1]*suf[i+1]
            lis.append(ans)

        lis.append(pre[-2])
        
        return lis

            