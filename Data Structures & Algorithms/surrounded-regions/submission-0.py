class Solution:
    def solve(self, board: List[List[str]]) -> None:
        n, m = len(board), len(board[0])
        directions = [(-1,0), (0,-1), (1,0), (0,1)]

        surrounded = [[True] * m for _ in range(n)]

        def bfs(source):
            q = deque([source])
            #print(q)

            while q:
                x, y = q.popleft()
                surrounded[x][y] = False

                for dx, dy in directions:
                    nx, ny = x + dx, y + dy
                    if (0 <= nx < n and 0 <= ny < m and board[nx][ny] == "O" and
                        surrounded[nx][ny]
                    ):
                        q.append((nx, ny))

        for i in range(n):
            for j in range(m):
                if board[i][j] == "O" and (i == 0 or i == n - 1 or j == 0 or j == m - 1):
                    bfs((i,j))

        for i in range(n):
            for j in range(m):
                if board[i][j] == "O" and surrounded[i][j]:
                    board[i][j] = "X"
