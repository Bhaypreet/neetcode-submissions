class Solution:
    def f(self,s,i,j):
        while(i<j):
            if s[i] != s[j]:
                return False
            i+=1
            j-=1
        return True

    def validPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s)-1

        while(i < j and s[i] == s[j]):
            i+=1
            j-=1
        if i >= j:
            return True

        return self.f(s,i+1,j) or self.f(s,i,j-1)