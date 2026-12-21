class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        IN = [0] * numCourses
        adj = {i: [] for i in range(numCourses)}

        order = [ ]
        firstCourse = 0

        # we make the Indegree map and the adj first
        for course, prereq in prerequisites:
            adj[prereq].append(course)
            IN[course] += 1


        Q = deque()

        # find the courses with 0 indegree and append them
        for course, indegree in enumerate(IN):
            if indegree == 0:
                Q.append(course)

        visited = 0
        while Q:
            prereq = Q.popleft()
            order.append(prereq)
            visited += 1
            for class_ in adj[prereq]:
                IN[class_] -= 1
                
                if IN[class_] == 0:
                    # we add it to the Q
                    Q.append(class_)


        if visited != numCourses:
            return []
        return order
