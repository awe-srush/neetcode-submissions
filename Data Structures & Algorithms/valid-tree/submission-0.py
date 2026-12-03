class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!= n-1:
            return False
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        visited = []
        q = deque([graph[0]])
        visited.append(0)

        while q:
            neighbors = q.popleft()
            for node in neighbors:
                if node not in visited:
                    q.append(graph[node])
                    visited.append(node)
        
        return len(visited) == n

        



        