class Solution:
    def f(self,i,adj,vis,parent):
        vis[i] = True
        parent[i] = True
        from collections import deque
        q = deque()
        q.append(i)

        for v in adj[i]:
            if vis[v] is False:
                if self.f(v,adj,vis,parent):
                    return True
            elif parent[v] is True:
                return True

        parent[i] = False
        return False


    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        for u,v in prerequisites:
            adj[v].append(u)

        vis = [False for _ in range(numCourses)]
        parent = [False for _ in range(numCourses)]

        for k in range(numCourses):
            if self.f(k,adj,vis,parent):
                return False
        return True

        