class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for a,b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1 

        taken = 0
        order = []
        q = deque(i for i in range(numCourses) if indegree[i] == 0)
        while q:
            c = q.popleft()
            taken += 1
            order.append(c)
            for nxt in graph[c]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    q.append(nxt)

        if taken == numCourses:
             return order 
        else:
            return []





        