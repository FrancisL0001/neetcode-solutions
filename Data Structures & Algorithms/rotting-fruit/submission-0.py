class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [(-1,0), (0,-1), (1,0), (0,1)]
        q = deque()
        numFresh = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i,j))

                if grid[i][j] == 1:
                    numFresh += 1
                
        res = 0
        while q:
            i, j = q.popleft()

            for di, dj in directions:
                ni, nj = i + di, j + dj
                if 0 <= ni < len(grid) and 0 <= nj < len(grid[0]) and grid[ni][nj] == 1:
                    grid[ni][nj] = 1 + grid[i][j]
                    q.append((ni, nj))
                    res = max(res, grid[ni][nj] - 2)
                    numFresh -= 1

        return res if numFresh == 0 else -1