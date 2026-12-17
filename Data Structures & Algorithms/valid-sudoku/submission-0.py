from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        square = defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board)):
                num = board[r][c]
                if num == ".":
                    continue
                square_idx = (r // 3) * 3 + (c // 3)
                if (
                    num in rows[r] or
                    num in cols[c] or
                    num in square[square_idx]
                ):
                    return False
                rows[r].add(num)
                cols[c].add(num)
                square[square_idx].add(num)
        return True
