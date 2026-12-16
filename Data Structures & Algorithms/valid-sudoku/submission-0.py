class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                num = str(board[i][j])
                row = num+"r"+str(i)
                col = num+"c"+str(j)
                box = num+"b"+str(i//3)+str(j//3)
                if (row in seen or col in seen or box in  seen):
                    return False
                seen.add(row)
                seen.add(col)
                seen.add(box)
        return True