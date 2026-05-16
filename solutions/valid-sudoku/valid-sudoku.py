class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen=set()
        for r in range(9):
            for c in range(9):
                val=board[r][c]
                if val==".":
                    continue
                
                if (r,"row",val) in seen or (c,"col",val) in seen or (r//3,c//3,"box",val) in seen:
                    return False
                seen.add((r,"row",val))
                seen.add((c,"col",val))
                seen.add((r//3,c//3,"box",val))
        return True
            