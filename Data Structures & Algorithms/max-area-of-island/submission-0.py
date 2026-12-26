class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # visited map
        visited = [[False for _ in range(len(grid[0]))] for _ in range(len(grid))]

        res = 0

        # define possible directions
        directions = [(-1,0), (0,-1), (1,0), (0,1)]

        n, m = len(grid), len(grid[0])

        def dfs(start): 
            x, y = start
            visited[x][y] = True

            count = 1

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] == 1 and not visited[nx] [ny]:
                    count += dfs((nx, ny))

            return count

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1 and not visited[i][j]:
                    res = max(res, dfs((i,j)))

        return res