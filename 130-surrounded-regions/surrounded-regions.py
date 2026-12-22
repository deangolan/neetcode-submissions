class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        N = len(board)
        M = len(board[0])

        seen = set()
        def dfs(i, j):
            if i < 0 or i >= N or j < 0 or j >= M or board[i][j] == "X" or (i, j) in seen:
                return
            seen.add((i, j))
            dfs(i-1, j)
            dfs(i+1, j)
            dfs(i, j-1)
            dfs(i, j+1)

        for i in range(0, N):
            dfs(i, 0)
            dfs(i, M-1)
        for j in range(1, M-1):
            dfs(0, j)
            dfs(N-1, j)

        for i, row in enumerate(board):
            for j, cell in enumerate(row):
                if cell != "X" and (i, j) not in seen:
                    board[i][j] = "X"
