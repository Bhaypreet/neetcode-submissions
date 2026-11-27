class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic ={}
        for item in nums:
            if item not in dic:
                dic[item] = 1
            else:
                dic[item]+=1

        lis = []

        while(k>0):
            max_key = max(dic,key = dic.get)
            lis.append(max_key)
            del dic[max_key]
            k-=1
        
        return lis