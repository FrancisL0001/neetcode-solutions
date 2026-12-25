class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n, m = len(board), len(board[0])
        visited = [[False for _ in range(m)] for _ in range(n)]
        dr = [(-1, 0), (0, -1), (1, 0), (0, 1)]
        def backtrack(start_idx, word_idx):
            if word_idx == len(word):
                return True

            x, y = start_idx 
            for dx, dy in dr:
                if 0 <= x + dx < n and 0 <= y + dy < m and board[x + dx][y + dy] == word[word_idx] and visited[x + dx][y + dy] != True:    
                    visited[x + dx][y + dy] = True
                    if backtrack((x + dx, y + dy), word_idx + 1):
                        return True
                    visited[x + dx][y + dy] = False

            return False

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == word[0]:
                    visited[i][j] = True
                    if backtrack((i, j), 1):
                        return True
                    visited[i][j] = False

        return False
                    
 