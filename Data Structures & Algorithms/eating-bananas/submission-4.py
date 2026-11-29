class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        hrs = h
        k = max(piles)
        l = 1
        r = max(piles)
        piles.sort()

        while (l <= r):
            mid = (l+r)//2
            a = 0
            for item in piles:
                if item%mid == 0:
                    a+=item//mid
                else:
                    a+= (item//mid)+1

            if a > hrs:
                l = mid+1
            elif a <= hrs:
                k = mid
                r = mid-1

        return k
                    
