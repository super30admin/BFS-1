class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        ##logid is maintain an indegreee for any prreqiusite if any course doesnt deoend
        #on it then make its indegree as 0 and add it to the queueu if the queue has elemetns equal to 
        # numcourse then all the courses are coveered

        indegree=[0]*numCourses
        graph={}
        #create the indegree array and the graph where prerequisite depends on course
        for pr in prerequisites:
            indegree[pr[0]]+=1
            if pr[1] not in graph:
                graph[pr[1]]=[]
            graph[pr[1]].append(pr[0])
        count=0
        q=deque()
        for i in range(numCourses):
            #whenever an indegress becomes 0 that means the prerequisite has no dependency on course add it to queue
            if indegree[i]==0:
                q.append(i)
                count+=1
        if not q:
            return False
        if count==numCourses:
            return True
        
        while q:
            curr=q.popleft()
            dependencies=graph.get(curr)
            if dependencies:
                for dep in dependencies:
                    indegree[dep]-=1
                    if indegree[dep]==0:
                        q.append(dep)
                        count+=1
                        if count==numCourses:
                            return True
        return False
            


        