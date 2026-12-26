class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = [[False for _ in range(len(grid[0]))] for _ in range(len(grid))]
        n, m = len(grid), len(grid[0])
        directions = [(-1,0), (0,-1), (1,0), (0,1)]
        def dfs(start : tuple):
            x, y = start
            visited[x][y] = True

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] == "1" and not visited[nx] [ny]:
                    dfs((nx, ny))

        count = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1" and not visited[i][j]:
                    dfs((i,j))
                    count += 1

        return count