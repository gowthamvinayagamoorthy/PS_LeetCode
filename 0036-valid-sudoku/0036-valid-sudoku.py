class Solution:
    def isValidSudoku(self, bo: list[list[str]]) -> bool:
        
        r=[set() for _ in range(9)]
        c=[set() for _ in range(9)]
        box=[set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                k=bo[i][j]
                if k!=".":
                    bx=(i//3)*3+(j//3)
                    
                    if k in r[i]:
                        return False
                    if k in c[j]:
                        return False
                    if k in box[bx]:
                        return False
                    r[i].add(k)
                    c[j].add(k)
                    box[bx].add(k)
        return True