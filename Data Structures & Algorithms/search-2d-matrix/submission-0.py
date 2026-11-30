class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        rows = len(matrix) # this will be 3 for a 3 * 4 matrix
        cols = len(matrix[0]) # 4 for 3 * 4 matrix
        left = 0
        right = (rows*cols) - 1

        while left <= right:
            m = (left + right) // 2

            r, c = m // cols, m % cols #converting m into r and c
        
            if matrix[r][c] == target:
                return True
            elif matrix[r][c] < target:
                left = m + 1
            else:
                right = m - 1
        return False