from collections import deque

class Solution:
    def canFinish(self, numCourses, prerequisites):
        # I create a graph where each course points to the courses that depend on it.
        # I count how many prerequisites each course has and start with courses that have none.
        # I remove completed courses from the graph, and if I can finish all courses, there is no cycle.

        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        queue = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        completed = 0

        while queue:
            course = queue.popleft()
            completed += 1

            for neighbor in graph[course]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return completed == numCourses


# Time Complexity: O(V + E) - We visit every course and prerequisite relationship once.
# Space Complexity: O(V + E) - The graph, indegree array, and queue require extra space.