class Solution:
    def f(self,grid,i,j,vis):
        row = [1,-1,0,0]
        col = [0,0,1,-1]
        vis[i][j] = True
        ans = 1

        from collections import deque
        q = deque()

        q.append((i,j))
        while q:
            u,v = q.popleft()
            for m in range(4):
                r = row[m]+u
                c = col[m]+v
                if r >= 0 and r < len(grid) and c >= 0 and c < len(grid[0]) and vis[r][c] is False and grid[r][c] == 1:
                    ans+=1
                    vis[r][c] = True
                    q.append((r,c))
        return ans

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        vis = [[False for _ in range(len(grid[0]))] for _ in range(len(grid))]

        ans = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1 and vis[i][j] is False:
                    ans = max(ans,self.f(grid,i,j,vis))

        return ans