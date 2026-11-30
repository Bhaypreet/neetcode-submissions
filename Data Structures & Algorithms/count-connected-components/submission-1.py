class Solution:
    def f(self,adj,i,vis):
        vis[i] =True
        from collections import deque
        q = deque()
        q.append(i)

        while q:
            u = q.popleft()
            for v in adj[u]:
                if vis[v] is False:
                    vis[v] =True
                    q.append(v)

        return 1

    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)

        ans = 0

        vis = [False for _ in range(n)]

        for i in range(n):
            if vis[i] is False:
                self.f(adj,i,vis)
                ans+=1
        return ans
