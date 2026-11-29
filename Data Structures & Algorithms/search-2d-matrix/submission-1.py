class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix[0])-1

        a = 0
        b = len(matrix)-1
        row = -1

        while(a <= b):
            mid = (a+b)//2
            if matrix[mid][l] <= target <= matrix[mid][r]:
                row = mid
                break
            elif target > matrix[mid][r]:
                a = mid+1
            elif target < matrix[mid][l]:
                b = mid-1

        if row == -1:
            return False

        while(l<=r):
            mid = (l+r)//2
            if target == matrix[row][mid]:
                return True
            elif matrix[row][mid] > target:
                r = mid-1
            else:
                l = mid+1

        return False

        