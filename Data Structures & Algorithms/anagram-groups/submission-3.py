class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        for item in strs:
            z = "".join(sorted(item))
            if z not in dic:
                dic[z] = []
                dic[z].append(item)
            else:
                dic[z].append(item)

        lis = []
        for key,value in dic.items():
            lis.append(value)

        return lis