class Solution:
    def f(self,i,adj,vis):
        from collections import deque
        q = deque()
        vis[i] = True
        q.append(i)
        ans = 1

        while q:
            for _ in range(len(q)):
                u = q.popleft()
                for v in adj[u]:
                    if vis[v] is False:
                        q.append(v)
                        vis[v] = True
            ans+=1

        return ans


    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        lis = []
        maxi = float('inf')
        for u,v in edges:
            adj[v].append(u)
            adj[u].append(v)

        for i in range(n):
            vis = [False for _ in range(n)]
            a = self.f(i,adj,vis)
            if a < maxi :
                lis = [i]
                maxi = a
            elif a == maxi :
                lis.append(i)

        return lis

        