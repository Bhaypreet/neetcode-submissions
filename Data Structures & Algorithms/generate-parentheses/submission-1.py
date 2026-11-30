class Solution:
    def f(self,n,m,lis,st):
        if n == 0 and m == 0 :
            lis.append(st)
            return
        if n < 0 or m < 0 :
            return

        if n == m :
            self.f(n-1,m,lis,st+"(")
        elif n < m :
            self.f(n-1,m,lis,st+"(")
            self.f(n,m-1,lis,st+")")
        else:
            self.f(n-1,m,lis,st+"(")
        
        return lis     
                
    def generateParenthesis(self, n: int) -> List[str]:
        return self.f(n,n,[],"")
        