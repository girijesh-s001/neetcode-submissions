class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        r = 0
        c = m*n -1
        while r<=c:
            mid = (r+c)//2
            val = matrix[mid//n][mid%n]
            if val==target:
                return True
            elif val > target:
                c = mid -1
            else:
                r = mid + 1
        return False