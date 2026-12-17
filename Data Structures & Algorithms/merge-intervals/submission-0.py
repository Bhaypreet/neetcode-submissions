class Solution:
    def merge(self, arr: List[List[int]]) -> List[List[int]]:
        arr.sort()

        lis = []
        lis.append(arr[0])

        for i in range(1,len(arr)):
            if lis[-1][1] >= arr[i][0]:
                lis[-1][1] = max(lis[-1][1], arr[i][1])
            else:
                lis.append(arr[i])

        return lis