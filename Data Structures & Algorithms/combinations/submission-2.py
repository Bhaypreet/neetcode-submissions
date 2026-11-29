class Solution:
    def f(self,n,k,lis,ans,i):
        if k == 0 :
            ans.append(lis[:])
            return lis

        if i > n:
            return lis

        lis.append(i)
        self.f(n,k-1,lis,ans,i+1)
        lis.pop()
        self.f(n,k,lis,ans,i+1)

        return ans

    def combine(self, n: int, k: int) -> List[List[int]]:
        return self.f(n,k,[],[],1)