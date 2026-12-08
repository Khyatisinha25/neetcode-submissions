class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            row_set=set()

            for i in range(9):
                num=board[row][i]
                if num ==".":
                    continue
            
                if num in row_set:
                    return False

                row_set.add(num)

        for col in range(9):
            col_set=set()

            for i in range(9):
                num=board[i][col]
                if num==".":
                    continue
                if num in col_set:
                    return False
                col_set.add(num)       
                  
        for start_row in range(0,9,3):
            for start_col in range(0,9,3):

                box_set=set()

                for row in range(start_row,start_row+3):
                    for col in range(start_col,start_col+3):

                        num=board[row][col]

                        if num==".":
                            continue
                        if num in box_set:
                            return False
                        box_set.add(num)       

        return True
       
        