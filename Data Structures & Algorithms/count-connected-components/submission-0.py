class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()
        count = 0

        for start in range(n):
            if start in visited:
                continue
            
            count += 1
            q = deque([start])
            visited.add(start)

            while q:
                node = q.popleft()
                for nei in graph[node]:
                    if nei not in visited:
                        q.append(nei)
                        visited.add(nei)
        
        return count


        