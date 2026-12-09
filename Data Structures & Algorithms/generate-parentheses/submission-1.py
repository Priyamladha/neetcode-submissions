class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
    
        def dfs(openC, closedC, curr, n):
            if len(curr) == n*2:
                res.append("".join(curr))
                return

            if openC < n:
                curr.append("(")
                dfs(openC + 1, closedC, curr, n)
                curr.pop()
            
            if closedC < openC:
                curr.append(")")
                dfs(openC, closedC + 1, curr, n)
                curr.pop()

        dfs(0, 0, [], n)

        return res