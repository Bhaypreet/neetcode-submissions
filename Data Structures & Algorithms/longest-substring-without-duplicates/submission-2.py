class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = ""
        z = 0
        for i in range(len(s)):
            if s[i] not in ans:
                ans+=s[i]
                z = max(z,len(ans))
            else:
                z = max(z,len(ans))
                while(s[i] in ans):
                    ans = ans[1:]
                ans+=s[i]
        return z

        
                

