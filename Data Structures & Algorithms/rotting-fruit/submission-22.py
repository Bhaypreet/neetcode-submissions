class Solution:
    def f(self, grid, q):
        from collections import deque

        row = [1,0,-1,0]
        col = [0,1,0,-1]

        ans = 0

        while q:

            for _ in range(len(q)):
                a,b = q.popleft()

                for k in range(4):
                    r = a + row[k]
                    c = b + col[k]

                    if r >= 0 and r < len(grid) and c >= 0 and c < len(grid[0]) and grid[r][c] == 1:
                        q.append((r,c))
                        grid[r][c] = 2

            if q:
                ans += 1

        return ans

    def orangesRotting(self, grid: List[List[int]]) -> int:
        from collections import deque

        q = deque()
        fresh = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == 2:
                    q.append((i,j))

                # elif grid[i][j] == 1:
                #     fresh += 1

        ans = self.f(grid,q)

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1

        return ans