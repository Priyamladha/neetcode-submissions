class TrieNode:

    def __init__(self) -> None:
        self.children = {}
        self.end = False

class Solution:
    def __init__(self) -> None:
        self.root = TrieNode()

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows = len(board)
        cols = len(board[0])
        for word in words:
            self.addWord(word)

        res, visit = set(), set()

        def dfs(r, c, node, word):
            if (c < 0 or r < 0 or r==rows or c==cols or
            board[r][c] not in node.children or
            (r, c) in visit ):
                return

            visit.add((r,c))
            node = node.children[board[r][c]]
            word += board[r][c]

            if node.end:
                res.add(word)

            dfs(r+1, c, node, word)
            dfs(r-1, c, node, word)
            dfs(r, c+1, node, word)
            dfs(r, c-1, node, word)

            visit.remove((r,c))

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, self.root, "")

        return list(res)

    def addWord(self, word : str):
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]

        curr.end = True

        