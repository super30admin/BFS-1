// Time Complexity : O(V+E)
// Space Complexity : O(V+E)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No
//Take a course which has no prerequisite first
//Check which all courses are dependent and remove all the dependencies
//repeat the procedure
class Solution {
    public boolean canFinish(int numCourses, int[][] prerequisites) {
        HashMap<Integer, List<Integer>> map = new HashMap<>();
        int[] indegrees = new int[numCourses];
        for(int[] prerequisite: prerequisites){
            int dependantNode = prerequisite[0];
            int independantNode = prerequisite[1];
            indegrees[dependantNode]++;
            if(!map.containsKey(independantNode)){
                map.put(independantNode, new ArrayList<>());
            }
            map.get(independantNode).add(dependantNode);
        }
        int count = 0;
        Queue<Integer> queue = new LinkedList<>();
        for(int i = 0; i<indegrees.length; i++){
            if(indegrees[i] == 0){
                queue.add(i);
                count++;
            }
        }
        if(count == numCourses) return true;
        if(queue.isEmpty()) return false;
        while(!queue.isEmpty()){
            int curr = queue.poll();
            List<Integer> children = map.get(curr);
            if(children != null){
                for(int child: children){
                    indegrees[child]--;
                    if(indegrees[child] == 0){
                        queue.add(child);
                        count++;
                        if(count == numCourses){
                            return true;
                        }
                    }
                }
            }
        }
        return false;
    }
}