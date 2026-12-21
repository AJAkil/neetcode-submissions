class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj = {i: [] for i in range(numCourses)}
        IN = [0] * numCourses
        P = {i: set() for i in range(numCourses)}

        for pre, course in prerequisites:
            adj[pre].append(course)
            IN[course] += 1
        res = [False] * len(queries)


        Q = deque([i for i in range(numCourses) if IN[i] == 0])

        while Q:
            u = Q.popleft()
            for v in adj[u]:
                IN[v] -= 1
                # add the parent prereq first
                P[v].add(u)
                # the tricky part, we need to also update the set with the parents prerequisite sets
                P[v].update(P[u])

                if IN[v] == 0:	
                    Q.append(v)


                
        for i, query in enumerate(queries):
            print(query)
            u = query[0]
            v = query[1]

            if u in P[v]:
                res[i] = True

        return res
 