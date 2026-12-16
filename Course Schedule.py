#Problem 2

# We use BFS to perform topological sort by starting with nodes that have zero incoming edges (indegree 0).
# As we visit each course, we reduce the indegree of its dependents and add them to the queue if their indegree becomes zero.
# If we can visit all courses this way, there's no cycle, and the courses can be completed.

#T: O(V+E)
#S: O(V+E) Where V is the number of courses and E is the number of prerequisites.

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegree = [0] * numCourses
        adj = [[] for i in range(numCourses)]
        for src, dst in prerequisites:
            indegree[src] += 1
            adj[dst].append(src)

        q = deque()
        for n in range(numCourses):
            if indegree[n] == 0:
                q.append(n)

        finish = 0
        while q:
            node = q.popleft()
            finish += 1
            for nei in adj[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)

        return finish == numCourses