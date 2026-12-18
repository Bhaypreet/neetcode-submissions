class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if len(s) == 0:
            return 0
        if len(s) ==1 :
            return 1


        maxi = 0
        l = 0
        r = 1
        dic = {s[l]:1}

        while(r < len(s)):
            if s[r] not in dic:
                dic[s[r]] = 1
                r+=1

            else:
                maxi = max(maxi,r-l)
                while(s[r] in dic and l <= r):
                    dic[s[l]] -=1
                    if dic[s[l]] == 0:
                        del dic[s[l]]
                    l+=1

        maxi = max(maxi,r-l)

        return maxi
                    
