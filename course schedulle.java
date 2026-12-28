// Time Complexity : O(V + E), where V is numCourses and E is the number of prerequisites
// Space Complexity : O(V + E), for the map, the indegree array and the queue
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// I can finish all the courses only if the prerequisites don't form a cycle, so I use topological sort with BFS.
// indegree[i] keeps the number of prerequisites that course i is still waiting for.
// My map links each prerequisite to the courses that depend on it.
// I add every course with an indegree of 0 to the queue, because I can take those right away.
// When I take a course from the queue, I reduce the indegree of each course that depends on it.
// If any of them drops to 0, it is ready, so I add it to the queue.
// At the end, if some indegree is still above 0, those courses are stuck because of a cycle, so I return false.
// Otherwise, I return true.
class Solution {
    public boolean canFinish(int numCourses, int[][] prerequisites) {
        int[] indegree=new int[numCourses];
        HashMap<Integer,List<Integer>> map=new HashMap<>();
        Queue<Integer> q=new LinkedList<>();
        for(int[] arr:prerequisites){
            int course=arr[0];
            int dependent=arr[1];
            if(!map.containsKey(dependent)){
                map.put(dependent,new ArrayList<>());
            }
            map.get(dependent).add(course);
            int val=indegree[course];
            indegree[course]=val+1;
        }
        
        for(int j=0;j<numCourses;j++){
            if(indegree[j]==0){
                q.add(j);
            }
        }
        while(!q.isEmpty()){
            int value=q.poll();
            List<Integer> slist=map.getOrDefault(value, new ArrayList<>());
            for(int i:slist){
                int subval=indegree[i];
                indegree[i]=subval-1;
                if(indegree[i]==0){
                    q.add(i);
                }
            }
        }
        for(int y:indegree){
            if(y>0){
                return false;
            }
        }
        return true;

    }
}
