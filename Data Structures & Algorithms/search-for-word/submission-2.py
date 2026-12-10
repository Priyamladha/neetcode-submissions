class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        visited = set()
        def dfs(r, c, i, word):
            
            if (r < 0 or c < 0 or r>=rows or c>=cols or
                (r,c) in visited or
                board[r][c] != word[i]):
                return

            visited.add((r,c))
            if i + 1 == len(word):
                return True
            i += 1
            ans = (dfs(r+1, c , i, word) or
            dfs(r-1, c , i, word) or
            dfs(r, c+1 , i, word) or
            dfs(r, c-1 , i, word))
            visited.remove((r,c))

            return ans

            
            
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0, word):
                    return True


        return False


