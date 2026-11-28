class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans = ""
        a = min(strs,key=len)
        for i in range(len(a)):
            z = a[i]
            for item in strs:
                if item[i] != z:
                    return ans
            ans+=z

        return ans
            