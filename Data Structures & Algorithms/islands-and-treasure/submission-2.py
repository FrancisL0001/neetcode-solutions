class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    q.append((i,j))

        while q:
            i,j = q.popleft()
            for x,y in [(0,1), (1,0), (0,-1), (-1,0)]:
                ni,nj = i+x,j+y
                if ni < 0 or ni >= len(grid) or nj < 0 or nj >= len(grid[0]): continue

                if grid[ni][nj] == 2**31 -1:
                    q.append((ni,nj))
                    grid[ni][nj] = 1 + grid[i][j]
