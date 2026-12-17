class Solution:
    def f(self,grid,i,j,vis):
        vis[i][j] = True
        from collections import deque
        q = deque()
        q.append((i,j))

        row = [1,0,-1,0]
        col = [0,1,0,-1]

        while q:
            a,b = q.popleft()
            for k in range(4):
                r = a+row[k]
                c = b+col[k]

                if r >= 0 and r < len(grid) and c >= 0 and c < len(grid[0]) and vis[r][c] == False and grid[r][c] == "1" :
                    q.append((r,c))
                    vis[r][c] = True

    def numIslands(self, grid: List[List[str]]) -> int:
        vis = [[False for _ in range(len(grid[0]))] for _ in range(len(grid))]
        ans = 0
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1" and vis[i][j] is False :
                    ans+=1
                    self.f(grid,i,j,vis)

        return ans