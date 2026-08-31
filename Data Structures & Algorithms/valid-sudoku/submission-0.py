class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_set = [set() for _ in range(9)]
        col_set = [set() for _ in range(9)]
        grid_set = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                value = board[i][j]
                if value == ".":
                    continue
                grid_index = (i//3)*3 + (j//3)
                if value in row_set[i] or value in col_set[j] or value in grid_set[grid_index]:
                    return False
                row_set[i].add(value)
                col_set[j].add(value)
                grid_set[grid_index].add(value)

        return True        