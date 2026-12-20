class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lo = 0 
        row_len = len(matrix[0])
        mid_row = row_len //2
        hi = row_len * len(matrix) - 1
        while lo <= hi: 
            mid = lo + (hi-lo)//2
            row = mid//row_len
            offset = mid % row_len 
            if target == matrix[row][offset]: 
                return True 
            elif target> matrix[row][offset]: 
                lo = mid + 1 
            else: 
                hi = mid - 1
        return False 

               


