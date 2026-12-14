class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        m, n = len(matrix), len(matrix[0])

        l, r = 0, m * n - 1

        while l <= r:
            m = (l + r) // 2
            v = matrix[m // n][m % n]

            if v == target:
                return True
            
            if v < target:
                l = m + 1
            else:
                r = m - 1
                
        return False
            
