from collections import deque
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for i in range(n)]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        visited = set()
        q = deque()
        c= 0
        for i in range(n):
            if i not in visited:
                c+=1
                visited.add(i)
                q.append(i)
                while q:
                    node = q.popleft()
                    for nei in graph[node]:
                        if nei not in visited:
                            visited.add(nei)
                            q.append(nei)
            else:
                continue
        return c