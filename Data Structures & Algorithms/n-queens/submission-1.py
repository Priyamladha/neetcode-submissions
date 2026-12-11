class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        matrix = [[0] * n for _ in range(n)]
        ans = []
        posDiag = set()
        negDiag = set()
        rowsTaken = set()

        def queenPossible(r, c, matrix):
            
            positiveDiag = r-c
            negativeDiag = r+c

            if positiveDiag in posDiag or negativeDiag in negDiag or r in rowsTaken:
                return False


            return True

        def dfs(c, matrix):
            if c == n:
                res = self.transformMatrix(matrix, n)
                ans.append(res)
                return

            for r in range(n):
                if queenPossible(r, c, matrix):
                    matrix[r][c] = 1
                    posDiag.add(r-c)
                    negDiag.add(r+c)
                    rowsTaken.add(r)
                    dfs(c+1, matrix)
                    matrix[r][c] = 0
                    posDiag.remove(r-c)
                    negDiag.remove(r+c)
                    rowsTaken.remove(r)
                
        dfs(0, matrix)

        return ans

    def transformMatrix(self, matrix, n):
        res = []

        for r in range(n):
            col = ""
            for c in range(n):
                if matrix[r][c]:
                    col += "Q"
                else:
                    col += "."
            res.append(col)

        return res
            

