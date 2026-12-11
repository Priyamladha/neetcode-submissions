class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        matrix = [[0] * n for _ in range(n)]
        ans = []

        def dfs(c, matrix):
            if c == n:
                res = self.transformMatrix(matrix, n)
                ans.append(res)
                return

            # print(matrix)
            for r in range(n):
                if self.queenPossible(r, c, matrix, n):
                    # print(r,c)
                    matrix[r][c] = 1
                    dfs(c+1, matrix)
                    matrix[r][c] = 0
                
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

    def queenPossible(self, r, c, matrix, n):
        directions = [[-1,-1], [0,-1], [1,-1]]

        for dr, dc in directions:
            if not self.checkInDirection(r, c, dr, dc, matrix, n):
                return False

        return True

    def checkInDirection(self, row, col, dr, dc, matrix, n):
        row += dr
        col += dc

        while row >= 0 and row < n and col >= 0 and col < n:
            if matrix[row][col]:
                return False
            row += dr
            col += dc

        return True
            

