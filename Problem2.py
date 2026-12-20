# Time Complexity : O(V+E)
# Space Complexity : O(V+E)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Create an indegree list and a hash map of prerequisite and its dependent courses.
#          2. For each course with indegree 0, append those to the queue and process their dependent course until their indegree becomes 0.
#          3. At the end, check if the count of completed courses is equal to the numCourses.

from collections import defaultdict
from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        inDegree = [0] * numCourses
        preMap = defaultdict(list)

        for c1, c2 in prerequisites:
            inDegree[c1] += 1
            preMap[c2].append(c1)
        
        q = deque()
        for i, degree in enumerate(inDegree):
            if degree == 0:
                q.append(i)

        completed = 0
        while q:
            c = q.popleft()
            completed += 1
            for course in preMap[c]:
                inDegree[course] -= 1
                if inDegree[course] == 0:
                    q.append(course)
        
        return completed == numCourses


                


