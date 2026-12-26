class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(len(board)):
            row_seen = set()
            col_seen = set()
            for j in range(len(board)):
                row_elem = board[i][j]
                col_elem = board[j][i]

                if row_elem!=".":
                    if (row_elem not in row_seen):
                        row_seen.add(row_elem)
                    else:
                        return False
                

                if col_elem!=".":
                    if (col_elem not in col_seen):
                        col_seen.add(col_elem)
                    else:
                        return False
        

        for i in range(0,len(board),3):
            for j in range(0,len(board),3):
                seen = set()
                for k in range(i,i+3):
                    for l in range(j,j+3):
                        elem = board[k][l]

                        if elem!=".":
                            if elem in seen:
                                return False
                            else:
                                seen.add(elem)
                
                    


        return True