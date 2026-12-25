class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        path = set()

        N = len(board)
        M = len(board[0])
        def dfs(r, c, i):
            if i == len(word):
                return True
            if r < 0 or c < 0 or r == N or c == M or (r, c) in path or board[r][c] != word[i]:
                return False
            path.add((r, c))
            if any(dfs(row, col, i+1) for row, col in [(r+1, c), (r-1, c), (r, c+1), (r, c-1)]):
                return True
            path.remove((r, c))

        
        return any(dfs(r, c, 0) for r, row in enumerate(board) for c, _ in enumerate(row))