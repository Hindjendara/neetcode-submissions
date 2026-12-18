class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #valid row 
        for row in board: # O(n) st n is the # of rows 
            digits = [x for x in row if x != "."]
            rowset = set(digits)
            if len(rowset) != len(digits): 
                return False 
        # valid column 
        for c in range(9): 
            col = [board[r][c] for r in range(9)]  
            digits = [x for x in col if x != "."]
            colset= set(digits)
            if len(colset)!=len(digits): 
                return False 
        #valid box 3x3
        for box_r in range(0,9,3): 
            for box_c in range (0,9,3):
                box = []
                for r in range(box_r, box_r+3): 
                    for c in range(box_c, box_c+3): 
                        box.append(board[r][c])
                digits = [x for x in box if x!= "."]
                boxset = set(digits)
                if len(boxset)<len(digits): 
                    return False 
        return True 



        

        


        