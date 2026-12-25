class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        parens = []
        def dfs(left, right):
            if right == n:
                res.append(''.join(parens))
                return
            if left < n:
                parens.append('(')
                dfs(left+1, right)
                parens.pop()
            if left > right:
                parens.append(')')
                dfs(left, right+1)
                parens.pop()

        dfs(0, 0)
        return res