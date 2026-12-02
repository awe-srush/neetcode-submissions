class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS = len(board)
        COLS = len(board[0])
        DIRS = [(0, -1), (0, 1), (1, 0), (-1, 0)]

        q = deque()
        for r in range(ROWS):
            for c in (0, COLS - 1):
                if board[r][c] == "O":
                    q.append((r,c))
                    board[r][c] = "T"

        for r in (0, ROWS - 1):
            for c in range(COLS):
                if board[r][c] == "O":
                    q.append((r,c))
                    board[r][c] = "T"

        while q:
            r, c = q.popleft()
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if nr >= 0 and nr < ROWS and nc >=0 and nc < COLS and board[nr][nc] == 'O':
                    q.append((nr,nc))
                    board[nr][nc] = 'T'

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                if board[r][c] == 'T':
                    board[r][c] = 'O'       

        