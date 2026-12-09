class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
        def dfs(openC, closedC, curr, n):
            if len(curr) == n*2:
                res.append(curr)
                return

            if openC < n:
                curr += "("
                dfs(openC + 1, closedC, curr, n)
                curr = curr[:-1]
            
            if closedC < openC:
                curr += ")"
                dfs(openC, closedC + 1, curr, n)

        dfs(0, 0, "", n)

        return res