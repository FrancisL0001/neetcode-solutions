class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int: 
        res = 0

        # define possible directions
        directions = [(-1,0), (0,-1), (1,0), (0,1)]

        n, m = len(grid), len(grid[0])

        def dfs(start): 
            x, y = start
            grid[x][y] = 0

            count = 1

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] == 1:
                    count += dfs((nx, ny))

            return count

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    res = max(res, dfs((i,j)))

        return res