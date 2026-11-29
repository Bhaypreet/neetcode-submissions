class Solution:
    def f(self,grid,i,j,vis):
        ans = 0
        from collections import deque
        q = deque()
        q.append((i,j))
        vis[i][j] = True
        row = [1,0,-1,0]
        col = [0,1,0,-1]

        while q:
            a,b = q.popleft()
            for k in range(4):
                r = row[k]+a
                c = col[k]+b

                if r>=len(grid) or r < 0 or c >= len(grid[0]) or c < 0 or grid[r][c] == 0 :
                    ans+=1
                else:
                    if vis[r][c] is False:
                        q.append((r,c))
                        vis[r][c] = True
        return ans

    def islandPerimeter(self, grid: List[List[int]]) -> int:
        vis = [[False for _ in range(len(grid[0]))] for _ in range(len(grid))]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return self.f(grid,i,j,vis)